# Odoo 19 Enterprise en producción con Chaskidoo

[Descargar esta guía en PDF](../assets/downloads/odoo-19-enterprise-chaskidoo.pdf){ .md-button .md-button--primary }

23 dic 2026 · @Manuel Vega

*Guía de implementación: del proyecto local a un servidor con HTTPS, módulos propios y respaldos*

Con Chaskidoo (`chk`) usted levanta Odoo 19 Enterprise en un servidor propio con un comando: `chk instance deploy --env prod`. Ese comando instala PostgreSQL en el servidor, crea la base y levanta Odoo en Docker. No actualiza sus módulos en la base, no reinicia Odoo cuando solo cambia el código y no respalda los datos. Esta guía cubre las dos partes.

## Avisos

- **Versión revisada.** Chaskidoo 0.1.7, publicada en PyPI y documentada al 23 de diciembre de 2026.
- **Origen.** Chaskidoo es el fork de [Manexware](https://www.manexware.com/) de Rocketdoo 3.22.0, de Horacio Montaño (HDMSoft), con licencia LGPL-3.0.
- **Qué se ejecutó.** Se creó un proyecto con el perfil `odoo19-ee`, PostgreSQL en el servidor y Traefik, y se generaron sus archivos de producción. También se probó con contenedores mínimos el efecto de un redespliegue. Los guiones del apéndice A se probaron con Docker y PostgreSQL simulados.
- **Qué no se ejecutó.** El despliegue completo contra un servidor real con Odoo Enterprise. Haga el primer recorrido en un servidor de prueba.
- **Independencia.** Este documento no es una publicación de Odoo S.A.

## Prefacio

La guía es para consultores y administradores que conocen Odoo, Linux y Git, y que van a operar una instancia propia. Se lee en orden la primera vez. Después, los capítulos 6 a 8 sirven como manual de operación.

Los ejemplos usan estos valores. Reemplácelos por los suyos.

| Elemento | Valor de ejemplo |
| --- | --- |
| Proyecto | `erp` |
| Dominio | `erp.miempresa.com` |
| Servidor y usuario SSH | `203.0.113.10`, usuario `deploy` |
| Base de datos y su usuario | `odoo_prod` |
| Módulos propios | `freight_base`, `freight_customs` |

> **Nota:** `rkd` sigue vivo dentro de Chaskidoo. La carpeta de configuración es `.rkd/` y varios mensajes sugieren comandos `rkd`. Son equivalentes a `chk`.

## Contenido

- [Avisos](#avisos)
- [Prefacio](#prefacio)
- [Contenido](#contenido)
- [Capítulo 1. Introducción](#capítulo-1-introducción)
  - [1.1 Qué hace Chaskidoo y qué queda de su lado](#11-qué-hace-chaskidoo-y-qué-queda-de-su-lado)
  - [1.2 Decisiones que conviene tomar antes](#12-decisiones-que-conviene-tomar-antes)
- [Capítulo 2. Arquitectura y dimensionamiento](#capítulo-2-arquitectura-y-dimensionamiento)
  - [2.1 Componentes](#21-componentes)
  - [2.2 Memoria y workers](#22-memoria-y-workers)
- [Capítulo 3. Preparación](#capítulo-3-preparación)
  - [3.1 Requisitos](#31-requisitos)
  - [3.2 Servidor](#32-servidor)
  - [3.3 Equipo de trabajo y proyecto](#33-equipo-de-trabajo-y-proyecto)
- [Capítulo 4. Enterprise y módulos propios](#capítulo-4-enterprise-y-módulos-propios)
  - [4.1 Enterprise con revisión fija](#41-enterprise-con-revisión-fija)
  - [4.2 Módulos propios en addons](#42-módulos-propios-en-addons)
  - [4.3 Dependencias de Python](#43-dependencias-de-python)
  - [4.4 Repositorios de terceros con Gitman](#44-repositorios-de-terceros-con-gitman)
  - [4.5 Validación previa](#45-validación-previa)
- [Capítulo 5. Despliegue a producción](#capítulo-5-despliegue-a-producción)
  - [5.1 Configurar el ambiente](#51-configurar-el-ambiente)
  - [5.2 Instalar Traefik](#52-instalar-traefik)
  - [5.3 Simular](#53-simular)
  - [5.4 Desplegar](#54-desplegar)
  - [5.5 Ajustar PostgreSQL](#55-ajustar-postgresql)
  - [5.6 Primer ingreso y módulos](#56-primer-ingreso-y-módulos)
- [Capítulo 6. Publicar cambios en los módulos](#capítulo-6-publicar-cambios-en-los-módulos)
  - [6.1 Por qué no basta con desplegar](#61-por-qué-no-basta-con-desplegar)
  - [6.2 Procedimiento](#62-procedimiento)
  - [6.3 Stage con datos de producción](#63-stage-con-datos-de-producción)
  - [6.4 Volver atrás](#64-volver-atrás)
  - [6.5 La alternativa chk deploy run](#65-la-alternativa-chk-deploy-run)
  - [6.6 Actualizar Odoo dentro de la versión 19](#66-actualizar-odoo-dentro-de-la-versión-19)
- [Capítulo 7. Operación](#capítulo-7-operación)
  - [7.1 Respaldos](#71-respaldos)
  - [7.2 Prueba de restauración](#72-prueba-de-restauración)
  - [7.3 Restaurar producción](#73-restaurar-producción)
  - [7.4 Recuperar en un servidor nuevo](#74-recuperar-en-un-servidor-nuevo)
  - [7.5 Logs y vigilancia](#75-logs-y-vigilancia)
  - [7.6 Seguridad](#76-seguridad)
  - [7.7 Opciones extra de odoo.conf](#77-opciones-extra-de-odooconf)
- [Capítulo 8. Solución de problemas](#capítulo-8-solución-de-problemas)
- [Apéndice A. Archivos de referencia](#apéndice-a-archivos-de-referencia)
- [Apéndice B. Lista de salida a producción](#apéndice-b-lista-de-salida-a-producción)
- [Publicaciones relacionadas](#publicaciones-relacionadas)

## Capítulo 1. Introducción

Chaskidoo tiene dos caminos hacia un servidor. Para producción use `chk instance`, que instala y mantiene la instancia completa. `chk deploy` solo copia módulos a un Odoo que ya existe.

### 1.1 Qué hace Chaskidoo y qué queda de su lado

**Tabla 1-1** Reparto de responsabilidades con PostgreSQL en el servidor y Traefik

| Tarea | Chaskidoo | Usted |
| --- | --- | --- |
| Construir la imagen y levantar Odoo | Sí |  |
| Instalar PostgreSQL en el servidor, crear el rol y dar acceso a los contenedores | Sí |  |
| Ajustar la memoria de PostgreSQL |  | Sí |
| Crear la base, instalar `base` y cambiar la clave de `admin` | Sí |  |
| Copiar `addons/` y `enterprise/` al servidor | Sí |  |
| Instalar Traefik, que obtiene y renueva el certificado HTTPS | Con un comando aparte | Ejecutarlo una vez por servidor |
| Reiniciar Odoo si solo cambió el código o `odoo.conf` |  | Sí |
| Instalar o actualizar módulos en la base (`-i`, `-u`) |  | Sí |
| Respaldar y restaurar la base y los adjuntos |  | Sí |
| Rotar los logs y vigilar el servicio |  | Sí |

### 1.2 Decisiones que conviene tomar antes

**Tabla 1-2** Decisiones y recomendación

| Decisión | Recomendación | Motivo |
| --- | --- | --- |
| Dónde corre PostgreSQL (`db_mode`) | `vps`, en el servidor y fuera de Docker | La base se administra y respalda aparte de los contenedores, y su rol no es superusuario |
| Proxy | `traefik` | Se instala una vez por servidor, enruta cada ambiente por sus etiquetas y renueva los certificados |
| Docker o nativo para Odoo | Docker | El modo nativo queda en HTTP por el puerto 8069, sin proxy |
| Cómo llega Enterprise | `rsync` desde su equipo | Usted fija la revisión. `clone` trae siempre lo último de la rama |
| Etiqueta de la imagen | Con fecha, como `19.0-20261215` | `19.0` cambia con el tiempo y deja de coincidir con su Enterprise |
| Módulos propios | Dentro de `addons/`, versionados en el proyecto | Lo que despliega es lo que está en Git |
| Base inicial | Desde cero | Restaurar una base de desarrollo lleva sus usuarios y ajustes a producción |
| Stage | Un segundo servidor si el presupuesto alcanza | Odoo aconseja separar las máquinas de prueba y producción |

Esta guía sigue la combinación `vps` y `traefik`. Chaskidoo también admite PostgreSQL en contenedor (`container`) o en otro servidor (`external`). Los proyectos nuevos usan exclusivamente Traefik; las configuraciones nginx heredadas se conservan solo para lectura y migración.

> **Importante:** con `clone`, cada despliegue mueve Enterprise a la última revisión de la rama 19.0, aunque usted solo quiera publicar un módulo propio.

> **Importante:** `chk instance import-db` no funciona con PostgreSQL en el servidor ni externo porque busca un servicio `db` que esos modos no crean. Use el guion `restaurar.sh` del apéndice A.

## Capítulo 2. Arquitectura y dimensionamiento

### 2.1 Componentes

*Diagram: Solo Traefik queda expuesto a Internet (Figura 2-1. Arquitectura de una instancia prod desplegada con Chaskidoo)*

+ Servidor Ubuntu
  + Traefik (Docker) · Certificado y redirección
  + erp-prod (Docker) (highlighted) · Odoo 19: workers y cron · Adjuntos en el volumen erp-prod-data
  + PostgreSQL 16 · Instalado fuera de Docker · Base y rol: odoo\_prod
  + /opt/odoo-prod · extra-addons · enterprise · prod/config/odoo.conf
  + /var/backups/odoo · Zip diario con base y adjuntos
+ Usuarios
+ Equipo de trabajo · addons y enterprise · .rkd/instance.yaml · .rkd/secrets
+ Copia externa · Fuera del servidor
+ Usuarios -> Traefik (Docker): HTTPS 443
+ Traefik (Docker) -> erp-prod (Docker): 8069
+ Traefik (Docker) -> erp-prod (Docker): 8072
+ erp-prod (Docker) -> PostgreSQL 16: 5432
+ Equipo de trabajo -> /opt/odoo-prod: rsync
+ /opt/odoo-prod -> erp-prod (Docker): montaje
+ PostgreSQL 16 -> /var/backups/odoo: respaldo
+ /var/backups/odoo -> Copia externa: copia

Hay dos contenedores: Traefik y Odoo. Solo Traefik publica puertos, el 80 y el 443, y llega a Odoo por la red de Docker `traefik-public`. Odoo llega a PostgreSQL por `host.docker.internal`, y PostgreSQL solo escucha en `localhost` y en la red de Docker.

Su código no va dentro de la imagen: Odoo lo lee de `/opt/odoo-prod` mediante montajes. Las dependencias de Python sí quedan en la imagen, igual que los repositorios traídos con Gitman.

> **Importante:** no guarde nada propio en `/opt/odoo-prod/prod` ni en `/opt/odoo-prod/extra-addons`. El siguiente despliegue borra lo que no exista en su proyecto y reescribe `odoo.conf`.

### 2.2 Memoria y workers

La [documentación de Odoo](https://www.odoo.com/documentation/19.0/administration/on_premise/deploy.html) estima un worker por cada 6 usuarios concurrentes, con un tope de (CPU × 2) + 1. Chaskidoo parte de 2 workers en prod.

Antes de desplegar suma 1 GiB por proceso (maestro, workers, cron y websocket) más 128 MiB de PostgreSQL. Si no alcanza, solo advierte. Esos 128 MiB son el valor de fábrica: al ajustar PostgreSQL necesitará más, y la tabla ya lo considera.

**Tabla 2-1** Dimensionamiento con el límite de 1 GiB por proceso de Odoo

| Usuarios concurrentes | Workers | CPU mínimas | Memoria que suma Chaskidoo | `shared_buffers` sugerido | RAM sugerida |
| --- | --- | --- | --- | --- | --- |
| Hasta 12 | 2 | 2 | 5,1 GiB | 1 GB | 8 GB |
| Hasta 24 | 4 | 2 | 7,1 GiB | 2 GB | 12 GB |
| Hasta 30 | 5 | 4 | 8,1 GiB | 3 GB | 16 GB |
| Hasta 54 | 9 | 4 | 12,1 GiB | 4 GB | 24 GB |

Chaskidoo reparte entre los procesos de Odoo las 100 conexiones que PostgreSQL acepta de fábrica (`db_max_connections`). Si stage y prod comparten servidor, reparta ese número entre ambos, por ejemplo 70 y 30.

Reserve disco para la imagen, la base, los adjuntos y el doble del tamaño de un respaldo. Chaskidoo recomienda al menos 5 GiB libres antes de empezar.

## Capítulo 3. Preparación

### 3.1 Requisitos

- Un servidor con Ubuntu 24.04 LTS y acceso `sudo`.
- Un registro DNS tipo A de `erp.miempresa.com` hacia el servidor. Let’s Encrypt lo necesita.
- Los puertos 80 y 443 abiertos a Internet, y el 22 solo desde sus direcciones.
- Salida desde el servidor hacia `services.odoo.com`, para validar la suscripción.
- Una suscripción Enterprise vigente y acceso al repositorio `odoo/enterprise` en GitHub.
- Un equipo con Linux, macOS (Intel o Apple Silicon) o Windows con WSL2. La imagen de Odoo 19 corre nativa en los Mac con chip M.

### 3.2 Servidor

1. Instale Docker desde su repositorio oficial.

**Ejemplo 3-1** Instalación de Docker en Ubuntu, según la [guía de Docker](https://docs.docker.com/engine/install/ubuntu/)

```bash
sudo apt update && sudo apt install -y ca-certificates curl rsync zip unzip
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

2. Cree el usuario de despliegue. Necesita `sudo` sin contraseña, porque Chaskidoo instala y configura PostgreSQL con él. Sin ese permiso, la verificación previa bloquea el despliegue.

**Ejemplo 3-2** Usuario, permisos y carpetas

```bash
sudo adduser --disabled-password --gecos "" deploy
sudo usermod -aG docker deploy
echo "deploy ALL=(ALL) NOPASSWD: ALL" | sudo tee /etc/sudoers.d/deploy
sudo chmod 440 /etc/sudoers.d/deploy
sudo visudo -c
sudo install -d -o deploy -g deploy -m 750 /opt/odoo-prod /opt/odoo-ops
sudo install -d -o deploy -g deploy -m 700 /var/backups/odoo /home/deploy/.ssh
# Pegue aquí su clave pública
echo "ssh-ed25519 AAAA... usted@equipo" | sudo tee /home/deploy/.ssh/authorized_keys
sudo chown deploy:deploy /home/deploy/.ssh/authorized_keys
sudo chmod 600 /home/deploy/.ssh/authorized_keys
```

3. Active el firewall antes del primer despliegue.

```bash
sudo ufw allow OpenSSH
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
```

Con `ufw` activo, Chaskidoo abre el puerto 5432 solo para las redes de Docker (`172.16.0.0/12`). No lo abra usted hacia Internet.

> **Importante:** la clave SSH de `deploy` da control total del servidor. Protéjala con contraseña, no la comparta y retírela cuando alguien deje el equipo.

### 3.3 Equipo de trabajo y proyecto

Necesita Python 3.10 o superior, `pipx`, Git, `ssh` y `rsync`. En macOS, `ssh` y `rsync` ya vienen instalados y `pipx` se agrega con `brew install pipx`. Para desarrollar en local, también Docker.

**Ejemplo 3-3** Creación del proyecto

```bash
pipx install 'chaskidoo==0.1.7'
chk --version
mkdir erp && cd erp
git init
chk init --profile odoo19-ee --ide pycharm --db-mode vps --proxy traefik
```

El perfil crea un proyecto con Odoo 19.0, PostgreSQL 16 y Python 3.12. `--db-mode` y `--proxy` guardan las opciones que el asistente propondrá para el servidor. Su entorno local no cambia: `chk up -d` siempre usa PostgreSQL en Docker.

El comando también escribe un `.gitignore` que deja fuera `enterprise/`, `.rkd/instance.yaml` y `.rkd/secrets/`.

> **Importante:** esos archivos no están en Git. Guarde `.rkd/instance.yaml` y `.rkd/secrets/` en el gestor de contraseñas de la empresa. Sin ellos, otra persona no puede desplegar igual que usted.

## Capítulo 4. Enterprise y módulos propios

### 4.1 Enterprise con revisión fija

No existe una imagen oficial de Odoo Enterprise. Se usa la imagen Community y se montan encima los módulos de `odoo/enterprise`. Ambas partes deben ser de fechas cercanas.

1. Elija una etiqueta con fecha en [Docker Hub](https://hub.docker.com/_/odoo). El 23 de diciembre de 2026 figuraba `19.0-20261215`.
2. Descargue Enterprise y ubíquelo en la última revisión de esa fecha.

**Ejemplo 4-1** Enterprise alineado con la imagen

```bash
git clone --branch 19.0 --shallow-since=2026-12-01 \
  git@github.com:odoo/enterprise.git enterprise
git -C enterprise checkout \
  "$(git -C enterprise rev-list -1 --before='2026-12-15 23:59' origin/19.0)"
git -C enterprise rev-parse HEAD > ENTERPRISE_REVISION
```

`ENTERPRISE_REVISION` sí va a Git. Así queda registrado qué Enterprise acompaña a cada versión del proyecto.

### 4.2 Módulos propios en addons

Ponga cada módulo directamente bajo `addons/`.

**Ejemplo 4-2** Estructura recomendada

```text
erp/
├── addons/
│   ├── freight_base/
│   └── freight_customs/
├── enterprise/              (fuera de Git)
├── ops/                     (guiones del apéndice A)
├── requirements.txt
├── ENTERPRISE_REVISION
└── .rkd/                    (configuración y claves)
```

Chaskidoo también acepta subcarpetas, como `addons/propios/`, y agrega cada una al `addons_path`. El orden en producción es Enterprise primero y luego sus carpetas.

> **Sugerencia:** evite subcarpetas si piensa usar `chk deploy run`. Ese comando copia todos los módulos a un mismo nivel, y un módulo de una subcarpeta quedaría duplicado en el servidor.

### 4.3 Dependencias de Python

Declare las librerías de sus módulos en `requirements.txt`, en la raíz del proyecto y con versión exacta. La construcción las instala y comprueba que Odoo todavía arranca. Si una librería rompe `cryptography`, agregue `pyopenssl` al archivo.

### 4.4 Repositorios de terceros con Gitman

Use Gitman para repositorios externos, como los de la OCA. `chk gitman init` crea `gitman.yaml` y los repositorios se descargan al construir la imagen. Los módulos deben estar en la raíz de cada repositorio: Chaskidoo no busca en una carpeta `addons/` intermedia.

**Ejemplo 4-3** Fuente fijada a un commit

```yaml
location: external_addons
sources:
  - repo: https://github.com/OCA/server-tools.git
    name: server-tools
    rev: 0123456789abcdef0123456789abcdef01234567   # un commit, no una rama
    type: git
    scripts:
      - sh /usr/lib/python3/dist-packages/odoo/install_dependencies.sh
default_group: ""
groups: []
```

> **Importante:** no apunte `rev` a una rama. Docker reutiliza la capa ya descargada mientras `gitman.yaml` no cambie, y los commits nuevos no llegarían al servidor.

Si el repositorio es privado y usa SSH, la construcción necesita su agente con la clave cargada: `eval $(ssh-agent)` y `ssh-add`.

### 4.5 Validación previa

**Ejemplo 4-4** Revisión de módulos y registro en Git

```bash
chk deploy validate -p addons
git add -A && git status      # confirme que no aparece ninguna clave
git commit -m "Proyecto inicial"
git tag v1.0.0
```

`chk ci init` genera un flujo de GitHub Actions que revisa estilo y manifiestos. En proyectos Enterprise omite la instalación de los módulos, porque el código no es público. Esa prueba queda a cargo de su ambiente stage.

> **Nota:** revise el workflow generado por `chk ci init` antes de activarlo y fije `chaskidoo==0.1.7` para que la automatización use la misma versión validada en esta guía.

## Capítulo 5. Despliegue a producción

El orden es: configurar, instalar Traefik, simular, desplegar, ajustar PostgreSQL e instalar aplicaciones. Ejecute los comandos `chk` desde la raíz del proyecto.

### 5.1 Configurar el ambiente

```bash
chk instance init
```

Responda **no** a stage si solo va a crear producción. Las demás respuestas están en la tabla 5-1.

**Tabla 5-1** Respuestas del asistente

| Pregunta | Respuesta |
| --- | --- |
| Deployment type | Docker |
| VPS hostname, SSH port, SSH user | `203.0.113.10`, `22`, `deploy` |
| Authentication method | SSH key |
| Odoo version | `19.0` |
| Docker image tag | `19.0-20261215`, la misma fecha de Enterprise |
| Proxy inverso (HTTPS) | Traefik |
| Domain | `erp.miempresa.com` |
| Email for Let’s Encrypt | Un correo que alguien lea |
| ¿Dónde se ejecuta PostgreSQL? | En el VPS |
| Puerto y versión de PostgreSQL | `5432` y `16` |
| DB user y Database name | `odoo_prod` y `odoo_prod` |
| Odoo master password | Enter, para que Chaskidoo la genere |
| Database for prod | None, a new database from scratch |
| Use Odoo Enterprise? | Sí, con *Transfer the local enterprise/ directory* |
| Use Gitman? | Sí, solo si tiene `gitman.yaml` con fuentes |
| Tune Odoo’s performance settings? | Sí, con los workers de la tabla 2-1 |
| Remote base path | `/opt/odoo-prod` |

El resultado queda en `.rkd/instance.yaml` y puede editarlo a mano. El ejemplo A-1 muestra el archivo completo.

> **Sugerencia:** suba `limit_time_cpu` y `limit_time_real` si importa archivos grandes. Los valores iniciales, 60 y 120 segundos, cortan una importación larga.

### 5.2 Instalar Traefik

Se hace una vez por servidor. Confirme antes que el dominio ya apunta a él.

```bash
dig +short erp.miempresa.com       # debe devolver 203.0.113.10
chk instance traefik --env prod
```

El comando crea la red `traefik-public` y deja Traefik en `/opt/traefik`. Pedirá el certificado cuando Odoo esté desplegado. Si otro servicio ocupa los puertos 80 o 443, lo informa y no escribe nada.

Desde la versión 2.11.2, [Traefik corta a los 60 segundos](https://doc.traefik.io/traefik/v2.11/migration/v2/) la lectura de una petición, incluida la subida de archivos. Amplíe ese límite en el servidor.

**Ejemplo 5-1** Bloque `entryPoints` en `/opt/traefik/traefik.yml`

```yaml
entryPoints:
  web:
    address: ":80"
  websecure:
    address: ":443"
    transport:
      respondingTimeouts:
        readTimeout: 600s
```

```bash
cd /opt/traefik && docker compose restart traefik
docker compose exec traefik traefik version
```

Repetir `chk instance traefik` conserva este archivo y los certificados ya emitidos.

> **Importante:** con Docker 29 necesita Traefik 2.11.31 o posterior. Las versiones previas no logran hablar con Docker y el dominio responde 404. Para actualizar: `docker compose pull && docker compose up -d` en `/opt/traefik`.

### 5.3 Simular

```bash
chk instance deploy --env prod --dry-run
```

La simulación entra al servidor solo para leer. Una marca `✗` impide el despliegue. Una marca `⚠` deja continuar, pero resuélvala: suele ser memoria, disco o Traefik.

### 5.4 Desplegar

```bash
chk instance deploy --env prod
```

La primera vez copia cientos de megabytes de Enterprise y construye la imagen. Chaskidoo recorre siete pasos:

1. Genera los archivos de configuración.
2. Prepara las carpetas remotas y la red de Traefik.
3. Transfiere configuración, Enterprise y módulos.
4. Construye la imagen.
5. Instala PostgreSQL si falta, crea el rol y la base, instala `base` y cambia la clave de `admin`.
6. Levanta Odoo.
7. Comprueba que Odoo responde y prueba la dirección pública.

Las claves quedan en `.rkd/secrets/instance_prod_db.env`. `ODOO_ADMIN_LOGIN_PASSWD` es la del usuario `admin`. `ODOO_ADMIN_PASSWD` es la clave maestra. `ODOO_PG_PASS` es la de PostgreSQL.

> **Nota:** el certificado puede tardar unos minutos. Si el navegador muestra uno no confiable, no ingrese claves: espere, y si continúa, revise `docker logs traefik`.

### 5.5 Ajustar PostgreSQL

En modo `vps`, Chaskidoo instala PostgreSQL con los valores de fábrica. Agregue los suyos en un archivo aparte, que los despliegues no tocan.

**Ejemplo 5-2** Ajuste inicial para un servidor de 12 GB, en `/etc/postgresql/16/main/conf.d/odoo-ajustes.conf`

```ini
shared_buffers = 2GB
effective_cache_size = 4GB
work_mem = 16MB
maintenance_work_mem = 256MB
random_page_cost = 1.1
max_connections = 100
```

```bash
sudo systemctl restart postgresql@16-main
cd /opt/odoo-prod/prod && docker compose restart web
sudo -u postgres psql -c 'SHOW shared_buffers'
```

Si cambia `max_connections`, ponga el mismo valor en `db_max_connections` de `.rkd/instance.yaml`, despliegue y reinicie Odoo.

> **Importante:** no edite `rkd-docker.conf`, en esa misma carpeta. Chaskidoo lo compara en cada despliegue y, si difiere, lo reescribe y reinicia PostgreSQL.

### 5.6 Primer ingreso y módulos

1. Entre a `https://erp.miempresa.com` con `admin`.
2. Cambie ese login por uno propio y active la verificación en dos pasos.
3. Registre el país y los datos de la compañía antes de instalar Contabilidad. Odoo elige la localización según el país.
4. Compruebe que Enterprise está activo.

**Ejemplo 5-3** Estado de `web_enterprise`; debe responder `installed`

```bash
ssh deploy@203.0.113.10
sudo -u postgres psql -d odoo_prod -tAc \
  "SELECT state FROM ir_module_module WHERE name = 'web_enterprise'"
```

5. Copie los guiones del apéndice A al servidor e instale sus módulos.

**Ejemplo 5-4** Instalación de módulos propios

```bash
# En su equipo
scp ops/*.sh deploy@203.0.113.10:/opt/odoo-ops/

# En el servidor
chmod 750 /opt/odoo-ops/*.sh
/opt/odoo-ops/modulos.sh instalar freight_base,freight_customs
```

6. Ingrese el código de suscripción en el aviso del panel de aplicaciones.
7. Configure el servidor de correo saliente y envíe una prueba.
8. Programe los respaldos del capítulo 7 antes de cargar datos reales.

> **Nota:** cada suscripción admite una sola base registrada. Registre solo la de producción.

## Capítulo 6. Publicar cambios en los módulos

Un despliegue de Chaskidoo copia el código, pero Odoo sigue ejecutando el anterior hasta que se reinicia. Los cambios en vistas, campos y datos necesitan además `-u`.

*Diagram: Ningún cambio llega a producción sin stage y sin respaldo (Figura 6-1. Ciclo de publicación de un cambio)*

+ Cambio en Git
+ Probar en stage
+ ¿Aprueba?
+ Respaldar prod (highlighted)
+ Desplegar código
+ Actualizar módulos
+ Verificar
+ Cambio en Git -> Probar en stage
+ Probar en stage -> ¿Aprueba?
+ ¿Aprueba? -> Respaldar prod: sí
+ ¿Aprueba? -> Cambio en Git: no: corregir
+ Respaldar prod -> Desplegar código
+ Desplegar código -> Actualizar módulos
+ Actualizar módulos -> Verificar

### 6.1 Por qué no basta con desplegar

Chaskidoo levanta Odoo con `docker compose up -d`. Si la imagen y el archivo de Compose no cambiaron, Docker deja el contenedor como está.

**Tabla 6-1** Resultado de la prueba con un contenedor mínimo y los mismos montajes

| Momento | Reinició | Código en disco | `odoo.conf` que ve el contenedor |
| --- | --- | --- | --- |
| Tras `build` y `up -d` | No | Nuevo | Anterior |
| Tras `restart web` | Sí | Nuevo | Nuevo |

Por eso un cambio de workers tampoco se aplica hasta reiniciar.

### 6.2 Procedimiento

Hágalo en una ventana acordada con los usuarios: Odoo se detiene mientras actualiza.

1. Suba la versión en el `__manifest__.py` de cada módulo, confirme en Git y cree la etiqueta.
2. Pruebe en stage con una copia reciente de producción (sección 6.3).
3. Respalde producción y confirme que el archivo existe.
4. Despliegue el código.
5. Actualice los módulos. El guion detiene Odoo, ejecuta `-u` y lo levanta si todo salió bien.
6. Verifique el ingreso y el flujo que cambió.

**Ejemplo 6-1** Publicación de la versión 1.1.0

```bash
git checkout v1.1.0
ssh deploy@203.0.113.10 /opt/odoo-ops/respaldo.sh
chk instance deploy --env prod
ssh deploy@203.0.113.10 /opt/odoo-ops/modulos.sh actualizar freight_base
chk deploy history
```

Si solo cambió código Python, sin campos nuevos, basta con reiniciar: `docker compose restart web`.

### 6.3 Stage con datos de producción

1. Cree `/opt/odoo-stage` en el servidor, con el usuario `deploy` como dueño (ejemplo 3-2).
2. Configure stage con `chk instance init`: su propio dominio, base y usuario `odoo_stage`, y la ruta `/opt/odoo-stage`.
3. Despliéguelo con `chk instance deploy --env stage`. Si está en otro servidor, instale antes Traefik allí con `chk instance traefik --env stage`.
4. Traiga los datos con el guion `restaurar.sh`.

Stage puede convivir con producción en el mismo servidor. Comparten Traefik, que los separa por dominio, y PostgreSQL, cada uno con su rol y su base.

**Ejemplo 6-2** Copia de producción hacia stage, en el servidor

```bash
ZIP=$(/opt/odoo-ops/respaldo.sh)
/opt/odoo-ops/restaurar.sh stage "$ZIP"
```

Si stage está en otro servidor, copie primero el zip y los guiones con `scp`.

Hacia stage, el guion usa la neutralización de Odoo: apaga el correo, los webhooks y las tareas programadas, y cada módulo agrega lo suyo. También genera otro identificador de base y borra el código de suscripción. Entre luego a stage con un administrador, para que Odoo actualice la dirección base.

> **Importante:** pruebe que sus propias integraciones quedaron apagadas. La neutralización solo cubre un módulo suyo si ese módulo incluye `data/neutralize.sql`. Revise facturación electrónica, webhooks y API externas.

Para actualizar módulos en stage use el mismo guion con otras variables: `COMPOSE_DIR=/opt/odoo-stage/stage DB=odoo_stage`.

### 6.4 Volver atrás

- **Si falló antes de `-u`:** despliegue la etiqueta anterior y reinicie.
- **Si falló durante o después de `-u`:** despliegue la etiqueta anterior y restaure el respaldo (sección 7.3). Volver solo el código deja la base con una estructura que no le corresponde.

### 6.5 La alternativa `chk deploy run`

Copia solo los módulos que usted indique y guarda en el servidor la versión anterior de sus archivos. Sirve para una corrección urgente.

Los valores del asistente no funcionan contra una instancia creada con `chk instance`:

- `addons_mount` es una ruta del servidor, no del contenedor. Debe ser `/opt/odoo-prod/extra-addons`.
- `restart_service` usa el comando antiguo `docker-compose` con el nombre del contenedor. Compose espera el nombre del servicio, `web`.
- `update_modules` llama a `odoo-bin`, y la imagen oficial instala el comando `odoo`. Además se corta a los 5 minutos.

El ejemplo A-5 trae una configuración que evita los tres problemas.

### 6.6 Actualizar Odoo dentro de la versión 19

Cambie juntos `odoo_tag` y la revisión de Enterprise (sección 4.1). Pruebe en stage con `modulos.sh actualizar all` y repita en producción con respaldo previo.

> **Importante:** no cambie `db_version` en un ambiente existente. Chaskidoo no migra los datos a otra versión mayor. Ese cambio exige respaldar, crear un servidor nuevo y restaurar. Tampoco instale otra versión mayor de PostgreSQL al lado: Chaskidoo configura siempre la más alta que encuentra.

## Capítulo 7. Operación

### 7.1 Respaldos

Chaskidoo no respalda la base en ningún despliegue. El guion del ejemplo A-2 toma la base desde el PostgreSQL del servidor y los adjuntos desde el contenedor, y los guarda en un zip con el formato de Odoo.

**Ejemplo 7-1** Respaldo diario a las 02:15, en `/etc/cron.d/odoo-respaldo`

```text
15 2 * * * deploy /opt/odoo-ops/respaldo.sh >> /var/backups/odoo/respaldo.log 2>&1
```

Un respaldo en el mismo disco no protege de perder el servidor. Cópielo afuera, cifrado y con aviso si falla.

```bash
rclone copy /var/backups/odoo remoto:odoo-prod --include "*.zip"
```

> **Nota:** con un respaldo diario puede perder hasta 24 horas de trabajo. Si eso no es aceptable, aumente la frecuencia o archive los WAL de PostgreSQL con una herramienta como pgBackRest.

### 7.2 Prueba de restauración

Una vez al mes, importe el último zip en stage con el ejemplo 6-2. Abra un documento con adjuntos y compare un saldo contable con producción.

### 7.3 Restaurar producción

El guion `restaurar.sh` detiene Odoo, carga el zip con `odoo db load` y vuelve a levantarlo. Hacia producción usa `--move`, que conserva el identificador de la base y con él el registro de la suscripción.

**Ejemplo 7-2** Restauración en el servidor

```bash
/opt/odoo-ops/respaldo.sh          # copia del estado actual, si todavía responde
/opt/odoo-ops/restaurar.sh prod /var/backups/odoo/odoo_prod_20261223_021500.zip
```

> **Importante:** el guion borra la base actual antes de cargar la otra, y por eso pide escribir su nombre. Ensáyelo en un servidor de prueba antes de necesitarlo.

El código desplegado debe ser el de la fecha del respaldo.

### 7.4 Recuperar en un servidor nuevo

1. Prepare el servidor (sección 3.2) y cambie el DNS.
2. Cambie `host` en `.rkd/instance.yaml`.
3. Ejecute `chk instance deploy --env prod`. Antes instale Traefik (sección 5.2). El despliegue instala PostgreSQL y crea el rol con la misma clave.
4. Repita los ajustes de Traefik y de PostgreSQL (secciones 5.2 y 5.5).
5. Copie los guiones y el zip al servidor, y ejecute `restaurar.sh prod`.
6. Vuelva a programar el cron.

### 7.5 Logs y vigilancia

En producción, Odoo escribe en un archivo dentro del contenedor. `docker compose logs web` sale casi vacío.

**Ejemplo 7-3** Consulta y limpieza del log

```bash
cd /opt/odoo-prod/prod
docker compose exec web tail -f /var/log/odoo/odoo-server.log
# El archivo no rota: vacíelo cada semana, después de guardar lo que necesite
docker compose exec -T web sh -c ': > /var/log/odoo/odoo-server.log'
```

Los errores de Traefik se ven con `docker logs traefik`. PostgreSQL escribe en `/var/log/postgresql/`, y Ubuntu rota esos archivos.

El log de Odoo se pierde cuando Docker recrea el contenedor. Vigile además, desde fuera del servidor:

- `https://erp.miempresa.com/web/health`, cada minuto.
- Espacio en disco, con alerta al 80 %.
- Fecha y tamaño del último respaldo externo.

### 7.6 Seguridad

**Tabla 7-1** Puntos que Chaskidoo deja abiertos

| Situación | Qué hacer |
| --- | --- |
| `deploy` tiene `sudo` sin contraseña | Limite el puerto 22 a sus direcciones o a una VPN, y use solo claves SSH |
| Chaskidoo no verifica la identidad del servidor al conectarse por SSH | Despliegue desde una red confiable o VPN, nunca con contraseña |
| `odoo.conf` contiene claves y es legible para otras cuentas del servidor | Mantenga `/opt/odoo-prod` en modo 750 y no dé cuentas a terceros |
| Stage y prod en el mismo servidor comparten PostgreSQL, y cada rol puede crear bases | Prefiera servidores separados si stage lo usan terceros |
| El despliegue reenvía su agente SSH al servidor | Cargue en el agente solo las claves necesarias |
| Traefik no limita los intentos de ingreso y accede al control de Docker | Active la verificación en dos pasos y actualice la imagen de Traefik cada mes |

Chaskidoo ya deja oculto el gestor de bases (`list_db = False`), activo `proxy_mode` y un `dbfilter` que limita Odoo a su propia base. El rol de PostgreSQL no es superusuario, como aconseja Odoo.

### 7.7 Opciones extra de odoo.conf

Chaskidoo solo permite ajustar siete opciones de rendimiento y reescribe el archivo en cada despliegue. Para cualquier otra opción, vuelva a agregarla después de desplegar.

**Ejemplo 7-4** Opción adicional tras un despliegue

```bash
cd /opt/odoo-prod/prod
grep -q '^limit_time_real_cron' config/odoo.conf || \
  echo 'limit_time_real_cron = 1800' >> config/odoo.conf
docker compose restart web
```

## Capítulo 8. Solución de problemas

**Tabla 8-1** Síntomas frecuentes

| Síntoma | Causa probable | Solución |
| --- | --- | --- |
| Desplegó y no ve el cambio | Odoo no se reinició o falta `-u` | `modulos.sh actualizar <módulo>` |
| La verificación previa se detiene en `postgresql on the vps` | `deploy` no tiene `sudo` sin contraseña | Revise `/etc/sudoers.d/deploy` |
| `PostgreSQL does not listen on` la IP de Docker | El servicio no arrancó con la nueva configuración | `sudo pg_lsclusters` y el log en `/var/log/postgresql/` |
| Odoo no llega a PostgreSQL | `ufw` se activó después del despliegue, o la red de Docker quedó fuera de `172.16.0.0/12` | Despliegue otra vez; revise el rango con `docker network inspect` |
| El dominio no responde | Falta Traefik, o no está en la red traefik-public | `chk instance traefik --env prod` |
| Traefik responde 404 o 502 | Odoo está detenido o arrancando, o Traefik es anterior a 2.11.31 | `docker compose ps` en `/opt/odoo-prod/prod` |
| Error de certificado | DNS mal apuntado o puerto 80 cerrado | Corrija ambos y ejecute `docker compose restart traefik` en `/opt/traefik` |
| La instalación de Traefik dice que el puerto está ocupado | Quedó un Nginx u otro servidor web | Deténgalo y repita el comando |
| Se corta la subida de un archivo grande | Traefik corta la lectura a los 60 segundos | Suba `readTimeout` (sección 5.2) |
| `import-db` dice que prod no está desplegado | No admite PostgreSQL fuera del Compose | Use `restaurar.sh` |
| La construcción falla al clonar | El agente SSH no tiene la clave | `ssh-add -l` y luego `ssh-add` |
| La construcción falla con `Odoo stopped importing` | Una librería reemplazó otra que Odoo usa | Fije versiones; pruebe con `pyopenssl` |
| Falta un repositorio de Gitman recién actualizado | Capa de Docker reutilizada | Cambie `rev` al commit nuevo |
| Un módulo propio no aparece en Aplicaciones | Falta actualizar la lista, o la carpeta no es legible para otros usuarios | Actualice la lista; use permisos 755 y 644 en `addons/` |
| Se corta una importación larga | `limit_time_real` en 120 segundos | Súbalo en `resources`, despliegue y reinicie |

Para ver el detalle de un error, ponga `-v` antes del subcomando: `chk -v instance deploy --env prod`.

## Apéndice A. Archivos de referencia

**Ejemplo A-1** `.rkd/instance.yaml` para 24 usuarios concurrentes

```yaml
environments:
  prod:
    type: docker
    vps:
      host: 203.0.113.10
      port: 22
      user: deploy
      auth_method: ssh_key
      ssh_key: ~/.ssh/id_ed25519
    odoo_version: "19.0"
    odoo_tag: "19.0-20261215"
    domain: erp.miempresa.com
    letsencrypt_email: ti@miempresa.com
    proxy: traefik
    db_mode: vps
    db_version: "16"
    db_port: 5432
    db_max_connections: 100
    db_user: odoo_prod
    db_name: odoo_prod
    use_enterprise: true
    enterprise_source: rsync
    use_gitman: false
    resources:
      workers: 4
      max_cron_threads: 1
      limit_time_cpu: 300
      limit_time_real: 600
    remote_path: /opt/odoo-prod
```

**Ejemplo A-2** `ops/respaldo.sh`

```bash
#!/usr/bin/env bash
set -euo pipefail
umask 077

COMPOSE_DIR=${COMPOSE_DIR:-/opt/odoo-prod/prod}
DB=${DB:-odoo_prod}
DEST=${DEST:-/var/backups/odoo}
KEEP_DAYS=${KEEP_DAYS:-14}

name="${DB}_$(date +%Y%m%d_%H%M%S).zip"
work=$(mktemp -d "$DEST/.work.XXXXXX")
trap 'rm -rf "$work"' EXIT

# Primero la base y luego los adjuntos: así no falta ningún archivo referenciado
cd /
sudo -n -u postgres pg_dump --no-owner "$DB" </dev/null > "$work/dump.sql"
mkdir "$work/filestore"
cd "$COMPOSE_DIR"
docker compose exec -T web sh -c \
  "tar -C /var/lib/odoo/filestore/$DB -cf - . || [ \$? -eq 1 ]" </dev/null \
  | tar -C "$work/filestore" -xf -
printf '{"odoo_dump": "1", "db_name": "%s", "major_version": "19.0"}\n' "$DB" > "$work/manifest.json"

(cd "$work" && zip -qr out.zip dump.sql manifest.json filestore && unzip -tq out.zip >/dev/null)
chmod 644 "$work/out.zip"
mv "$work/out.zip" "$DEST/$name"
find "$DEST" -maxdepth 1 -name "${DB}_*.zip" -mtime +"$KEEP_DAYS" -delete
echo "$DEST/$name"
```

**Ejemplo A-3** `ops/modulos.sh`

```bash
#!/usr/bin/env bash
set -euo pipefail
case "${1:-}" in
  instalar)   FLAG=-i ;;
  actualizar) FLAG=-u ;;
  *) echo "Uso: modulos.sh instalar|actualizar modulo1,modulo2" >&2; exit 2 ;;
esac
MODULES=${2:?Falta la lista de módulos}
COMPOSE_DIR=${COMPOSE_DIR:-/opt/odoo-prod/prod}
DB=${DB:-odoo_prod}
cd "$COMPOSE_DIR"

docker compose stop web </dev/null
if docker compose run --rm -T -l traefik.enable=false web \
     odoo -d "$DB" "$FLAG" "$MODULES" --workers=0 --max-cron-threads=0 \
     --stop-after-init --log-level=info --logfile= </dev/null; then
  docker compose up -d web </dev/null
  echo "Listo: $1 $MODULES"
else
  echo "Falló y Odoo sigue detenido. Revise el error antes de levantarlo." >&2
  exit 1
fi
```

**Ejemplo A-4** `ops/restaurar.sh`

```bash
#!/usr/bin/env bash
set -euo pipefail
ENVIRONMENT=${1:-}
ZIP=${2:-}
case "$ENVIRONMENT" in
  prod)  FLAG=--move ;;        # conserva el identificador de la base
  stage) FLAG=--neutralize ;;  # apaga correo, tareas y webhooks
  *) echo "Uso: restaurar.sh prod|stage /ruta/respaldo.zip" >&2; exit 2 ;;
esac
[ -f "$ZIP" ] || { echo "No existe el archivo: $ZIP" >&2; exit 2; }
ZIP=$(realpath "$ZIP")
COMPOSE_DIR=${COMPOSE_DIR:-/opt/odoo-$ENVIRONMENT/$ENVIRONMENT}
DB=${DB:-odoo_$ENVIRONMENT}

read -r -p "Se borrará la base $DB. Escriba su nombre para continuar: " answer
[ "$answer" = "$DB" ] || { echo "Cancelado." >&2; exit 1; }

cd "$COMPOSE_DIR"
docker compose stop web </dev/null
if ! docker compose run --rm -T -l traefik.enable=false \
     -v "$ZIP:/tmp/restaurar.zip:ro" web \
     odoo db load --force "$FLAG" "$DB" /tmp/restaurar.zip </dev/null; then
  echo "La restauración falló y Odoo sigue detenido." >&2
  exit 1
fi
if [ "$ENVIRONMENT" = stage ]; then
  cd /
  sudo -n -u postgres psql -v ON_ERROR_STOP=1 -q -d "$DB" <<'SQL'
DELETE FROM ir_config_parameter WHERE key IN ('database.enterprise_code', 'web.base.url.freeze');
SQL
  cd "$COMPOSE_DIR"
fi
docker compose up -d web </dev/null
echo "Restaurado $ZIP en $DB"
```

**Ejemplo A-5** `.rkd/deploy.yaml` compatible con una instancia de Chaskidoo

```yaml
modules:
  auto_detect: true
  base_path: addons
targets:
  produccion:
    type: vps
    enabled: true
    require_confirmation: true
    connection:
      host: 203.0.113.10
      port: 22
      user: deploy
      ssh_key: ~/.ssh/id_ed25519
    deployment_type: docker
    docker:
      container_name: erp-prod
      compose_path: /opt/odoo-prod/prod
      addons_mount: /opt/odoo-prod/extra-addons
    post_deploy:
      restart_service: false
      update_modules: false
      custom_commands:
        - cd /opt/odoo-prod/prod && docker compose restart web
backup:
  enabled: true
  keep_last: 5
  path: rkd_backups
validations:
  check_manifest: true
  check_python_syntax: true
  check_xml_syntax: true
```

Ejecútelo con `chk deploy run -t produccion -m freight_base`. Después corra `modulos.sh actualizar freight_base` si cambiaron vistas, campos o datos.

## Apéndice B. Lista de salida a producción

- [ ] El dominio apunta al servidor y HTTPS responde con certificado válido
- [ ] Traefik es 2.11.31 o posterior y tiene ampliado `readTimeout`
- [ ] La etiqueta de la imagen y la revisión de Enterprise son de la misma fecha
- [ ] La simulación termina sin `✗` ni `⚠`
- [ ] PostgreSQL tiene su ajuste de memoria y el puerto 5432 no responde desde Internet
- [ ] `web_enterprise` figura como `installed` y la suscripción está registrada
- [ ] El login ya no es `admin` y los administradores usan verificación en dos pasos
- [ ] `.rkd/instance.yaml` y `.rkd/secrets/` están en el gestor de contraseñas
- [ ] El respaldo diario corre y llega a una ubicación externa
- [ ] Se restauró un respaldo en stage y se revisaron los adjuntos
- [ ] Se ensayó la restauración del ejemplo 7-2
- [ ] La vigilancia externa avisa a una persona concreta
- [ ] El correo saliente entrega fuera de la empresa
- [ ] La versión desplegada tiene etiqueta en Git

## Publicaciones relacionadas

Consultadas el 23 de diciembre de 2026.

- Chaskidoo: [documentación](https://mangrovex.github.io/chaskidoo/), [stage y producción](https://mangrovex.github.io/chaskidoo/despliegue/), [PostgreSQL](https://mangrovex.github.io/chaskidoo/despliegue/postgresql/), [proxy](https://mangrovex.github.io/chaskidoo/despliegue/proxy/), [addons con Gitman](https://mangrovex.github.io/chaskidoo/despliegue/addons-gitman/), [macOS](https://mangrovex.github.io/chaskidoo/macos/) y [código fuente](https://github.com/mangrovex/chaskidoo). Las páginas internas se leyeron en el repositorio.
- Rocketdoo, el proyecto de origen: [documentación](https://rkd-docs.readthedocs.io/en/latest/) y [código fuente](https://github.com/HDM-soft/rocketdoo)
- Odoo 19: [configuración del sistema](https://www.odoo.com/documentation/19.0/administration/on_premise/deploy.html), [registro de la base](https://www.odoo.com/documentation/19.0/administration/on_premise.html) y [línea de comandos](https://www.odoo.com/documentation/19.0/developer/reference/cli.html). El texto se leyó en el repositorio oficial de la documentación.
- [Imagen oficial de Odoo](https://hub.docker.com/_/odoo) en Docker Hub
- [Instalación de Docker Engine en Ubuntu](https://docs.docker.com/engine/install/ubuntu/)
- Formato editorial de referencia: [IBM Redpaper REDP-5746](https://www.redbooks.ibm.com/abstracts/redp5746.html)

