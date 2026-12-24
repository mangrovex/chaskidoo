<p align="center">
  <img src="https://raw.githubusercontent.com/mangrovex/chaskidoo/main/assets/brand/chaskidoo-lockup-light.svg" alt="chaskidoo" height="96">
</p>

# Chaskidoo

[![PyPI](https://img.shields.io/badge/PyPI-chaskidoo-3775A9?logo=pypi&logoColor=white)](https://pypi.org/project/chaskidoo/)
[![Version](https://img.shields.io/pypi/v/chaskidoo?label=version)](https://pypi.org/project/chaskidoo/)
[![Python](https://img.shields.io/pypi/pyversions/chaskidoo?logo=python&logoColor=white)](https://pypi.org/project/chaskidoo/)
[![License](https://img.shields.io/pypi/l/chaskidoo)](LICENSE)

📖 Documentación: **https://mangrovex.github.io/chaskidoo/**

📦 Versión documentada: **[v0.1.6](https://github.com/mangrovex/chaskidoo/tree/v0.1.6)** · [PyPI 0.1.6](https://pypi.org/project/chaskidoo/0.1.6/)

**Chaskidoo** es un framework de línea de comandos para crear, operar y desplegar entornos de **Odoo 15 a 20**,
Community o Enterprise, con Docker. No necesitas clonar una plantilla: instala la herramienta, crea un directorio y deja
que `chk` genere la estructura, valide los puertos y prepare el entorno de desarrollo.

Como los chaskis llevaban mensajes por el Qhapaq Ñan, Chaskidoo lleva tus módulos desde desarrollo hasta stage y
producción. Funciona en Linux, macOS y WSL2, y permite:

- crear un proyecto Odoo guiado o reproducible con perfiles;
- operar Docker Compose con comandos cortos como `chk up`, `chk logs` y `chk down`;
- gestionar repositorios externos, Mailpit, Traefik y una interfaz web local;
- desplegar instancias completas con PostgreSQL en Docker, en el VPS o en un servicio externo;
- publicar con Traefik + Let's Encrypt; las configuraciones nginx anteriores se leen para facilitar su migración.

Chaskidoo es el fork de Manexware de [Rocketdoo](https://pypi.org/project/rocketdoo/) 3.22.0, desarrollado originalmente
por Horacio Montaño / HDMSoft bajo licencia **LGPL-3.0**. El README original se conserva en
[README_ROCKETDOO.md](README_ROCKETDOO.md) y el paquete Python interno sigue llamándose `rocketdoo` para facilitar la
sincronización con upstream.

## Inicio rápido

Instálalo como aplicación aislada con `pipx`. El ejemplo usa Odoo 19 Community y requiere Python ≥ 3.10,
Docker en ejecución y Docker Compose.

```bash
pipx install 'chaskidoo==0.1.6'
chk --version
mkdir mi-odoo && cd mi-odoo
chk init --profile odoo19-ce --ide vscode --db-mode vps --proxy traefik
chk up -d
chk status
chk logs -f odoo-mi-odoo
```

Los comandos `chaskidoo`, `rkd` y `rocketdoo` son alias de `chk` (el mismo punto de entrada).
`chk --version` debe mostrar `Chaskidoo, version 0.1.6`. Odoo estará en http://localhost:8069 si el puerto está libre.
Los perfiles de Odoo 19 usan puertos fijos 8069 y 8888 y contraseña maestra inicial `admin`; cambia
`admin_passwd` en `config/odoo.conf` antes de exponer el entorno. Sin `-d`, `chk up` queda en primer plano y
`chk logs` necesita el nombre o ID del contenedor.

### Odoo 19 Enterprise y addons personalizados

En otro directorio vacío, con los puertos libres (o tras detener el proyecto anterior con `chk down`):

```bash
mkdir mi-odoo-ee && cd mi-odoo-ee
chk profiles show odoo19-ee
chk init --profile odoo19-ee --ide pycharm --db-mode vps --proxy traefik
git clone --branch 19.0 git@github.com:odoo/enterprise.git enterprise
chk gitman init
chk build --rebuild
chk status
```

Enterprise requiere una suscripción y acceso autorizado al repositorio de Odoo. Chaskidoo configura el montaje y el
`addons_path`, pero no incluye ni descarga los addons Enterprise. `chk gitman init` declara repositorios externos;
omítelo si no los necesitas. Para repositorios privados usa un agente SSH con una llave autorizada.
Consulta [Primeros pasos](docs/primeros-pasos.md) y [Addons con Gitman](docs/despliegue/addons-gitman.md).

Para llevar un proyecto completo a producción, consulta la
**[guía de Odoo 19 Enterprise con Chaskidoo](https://mangrovex.github.io/chaskidoo/guias/odoo-19-enterprise-produccion/)**.
Incluye preparación del VPS, Enterprise y addons propios, PostgreSQL, Traefik, despliegue, actualización de módulos,
respaldos, restauración y operación. También está disponible como
**[PDF descargable](https://mangrovex.github.io/chaskidoo/assets/downloads/odoo-19-enterprise-chaskidoo.pdf)**.

### Opciones de despliegue

Cambia el **despliegue de instancias Docker** (stage y prod) para elegir **dónde corre PostgreSQL**. Los entornos
nuevos usan Traefik como único proxy inverso:

| Opción | Valores | Qué hace |
|---|---|---|
| `db_mode` | `container` | Contenedor `postgres` dentro del compose (comportamiento original) |
| | `vps` | PostgreSQL **instalado en el VPS**, fuera de Docker. rkd lo instala, crea el rol y abre el acceso a los contenedores |
| | `external` | Otro servidor o servicio gestionado (RDS, Cloud SQL, servidor de BD). rkd no lo administra |
| `proxy` | `traefik` | Contenedor Traefik con labels y Let's Encrypt |

El entorno local de desarrollo (`chk up -d`) **no cambia**: siempre tiene su contenedor de PostgreSQL.

## Dónde se pregunta

1. **`chk init`** — en modo interactivo pregunta:
   - *¿VS Code o PyCharm Community?*
   - *¿PostgreSQL en Docker o en el VPS?* (Docker / VPS / externo)

   Guarda el default de despliegue en `.rkd/instance_defaults.yaml`. Sin preguntas:
   `chk init --profile odoo19-ee --ide pycharm --db-mode vps --proxy traefik`.
2. **`chk instance init`** — propone esas respuestas por defecto. PostgreSQL se elige independientemente por entorno.
   Lo que vale al desplegar es `.rkd/instance.yaml`.

## Instalación

```bash
pipx install chaskidoo
chk --version
```

Para una instalación reproducible: `pipx install 'chaskidoo==0.1.6'`. Para actualizar una instalación existente:
`pipx upgrade chaskidoo` y después `chk --version`. Sin versión fija se obtiene la disponible en PyPI.

En Ubuntu y Debian, no instales Chaskidoo directamente en el Python del sistema con `sudo pip` ni con
`--break-system-packages`: usa `pipx` para evitar conflictos con paquetes administrados por APT. Consulta la
[guía de instalación](https://mangrovex.github.io/chaskidoo/instalacion/).

Desde un clon, también puedes instalarlo con `pipx install -e .`.

## macOS

Chaskidoo corre en macOS (Intel y Apple Silicon M1–M4) además de Linux y WSL2. Los VPS siguen siendo Linux.

**Requisitos en el Mac**

| Herramienta | Cómo | Para qué |
|---|---|---|
| Python ≥ 3.10 | `brew install python@3.12` (comprueba `python3 --version`) | Chaskidoo |
| Docker | Docker Desktop, OrbStack o Colima | entorno local |
| rsync, ssh, ssh-agent | vienen con macOS | despliegue |
| sshpass (opcional) | `brew install sshpass` | solo si el VPS usa contraseña en vez de llave |

Instalación recomendada, aislada del Python del sistema:

```bash
brew install pipx && pipx ensurepath
pipx install chaskidoo
```

**Qué hace distinto en Mac**

- **Apple Silicon + Odoo 15–17**: la imagen oficial `odoo` solo publica builds arm64 desde la 18. `chk init` lo detecta
  y agrega `platform: linux/amd64` al servicio `web` del compose local, que corre emulado. Activar
  *Settings → General → Use Rosetta for x86_64/amd64 emulation* en Docker Desktop lo hace mucho más rápido.
  Odoo 18, 19 y 20 corren nativos en arm64. En Linux y en Mac Intel el compose queda igual que antes.
- **Archivos del Finder**: el despliegue excluye `.DS_Store`, `._*`, `__pycache__/` y `*.pyc` al subir addons y Enterprise.
- **Mensajes de instalación**: sugieren `brew install …` en vez de `apt`.
- **Dominios locales** (`chk traefik`): en Mac el dominio propuesto termina en `.test` (`.local` es Bonjour y resuelve
  lento) y la guía incluye `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder` después de editar `/etc/hosts`.
- Las opciones de rsync usadas (`-avz --delete --exclude`) funcionan con el rsync de macOS (2.6.9 y openrsync).

La integración continua (`.github/workflows/tests.yml`) ejecuta las pruebas y un `chk init` real en
`macos-latest` (Apple Silicon) y `ubuntu-latest`, con Python 3.10 y 3.12.

## Ejemplo de `.rkd/instance.yaml`

No publiques el archivo real: el asistente puede escribir en él la contraseña maestra `admin_passwd`.
El ejemplo siguiente no incluye secretos.

```yaml
environments:
  stage:
    type: docker
    vps: {host: 203.0.113.10, user: ubuntu, auth_method: ssh_key, ssh_key: ~/.ssh/id_ed25519}
    odoo_version: "19.0"
    domain: stage.cliente.com
    letsencrypt_email: soporte@manexware.com   # traefik_email también se acepta
    proxy: traefik
    db_mode: vps            # PostgreSQL en el mismo VPS
    db_version: "16"        # versión a instalar en el VPS
  prod:
    type: docker
    vps: {host: 203.0.113.20, user: ubuntu, auth_method: ssh_key, ssh_key: ~/.ssh/id_ed25519}
    odoo_version: "19.0"
    domain: erp.cliente.com
    letsencrypt_email: soporte@manexware.com
    proxy: traefik
    db_mode: external
    db_host: pg.cliente.com
    db_port: 5432
    db_sslmode: require
    db_version: "16"
    db_max_connections: 200
```

Un `instance.yaml` del rocketdoo original (sin `proxy` ni `db_mode`) sigue funcionando igual: `container` + `traefik`.

## PostgreSQL en el VPS (`db_mode: vps`)

En cada despliegue (paso 5) rkd ejecuta en el VPS, con `sudo`, un script idempotente que:

1. instala PostgreSQL si no hay ninguno (la versión de `db_version`; si la distribución no la trae, habilita apt.postgresql.org);
2. escucha en `localhost` y en la IP del bridge de Docker (`172.17.0.1`), que es a donde apunta `host.docker.internal`;
3. agrega a `pg_hba.conf` el acceso del rol desde las redes de Docker (`172.16.0.0/12`, scram-sha-256);
4. si UFW está activo, abre el puerto solo para esas redes;
5. hace que `postgresql` arranque después de `docker.service` (para que la IP del bridge exista);
6. crea el rol con `LOGIN CREATEDB` o realinea su contraseña.

La contraseña se genera la primera vez y se guarda en `.rkd/secrets/instance_<env>_db.env` (ignorado por git).
Requisitos: Debian/Ubuntu, root o `sudo` sin contraseña. Stage y prod en el mismo VPS comparten el cluster, cada uno con su rol.

## PostgreSQL externo (`db_mode: external`)

- El **rol** debe existir; necesita `CREATEDB` **o** que la base ya exista con `OWNER <rol>`.
- `pg_hba.conf` del servidor debe permitir la IP del VPS.
- La contraseña **no** va en `instance.yaml`: el asistente la guarda en `.rkd/secrets/`, o se pasa con
  `INSTANCE_PROD_DB_PASSWORD` / `INSTANCE_STAGE_DB_PASSWORD`. Nunca se genera una aleatoria.

## Flujo de despliegue

```bash
chk instance init                       # stage/prod, desde un proyecto inicializado
chk instance deploy --env stage --dry-run
chk instance deploy --env stage
chk instance status
```

El ensayo consulta el VPS por SSH y renderiza archivos temporales sin transferir ni desplegar; si falla una
comprobación bloqueante, termina con código distinto de cero. Después del despliegue ejecuta solo el comando del
proxy: `chk instance traefik --env stage`. Un entorno heredado con `proxy: nginx` puede inspeccionarse, pero los
comandos mutantes se bloquean antes de SSH. Consulta la [migración manual](docs/despliegue/nginx-to-traefik.md);
Chaskidoo no elimina archivos nginx remotos.

## Cómo funciona por dentro

- `templates/instance/docker-compose.jinja`: Traefik con labels y red `traefik-public`, más ramas por `db_mode`
  (servicio `db` o `extra_hosts: host.docker.internal` + secreto `pgpass`).
- Con PostgreSQL fuera del compose, `psql`/`createdb`/`pg_restore`/`pg_isready` corren en contenedores efímeros de la imagen
  de Odoo (`docker compose run --rm --no-deps -l traefik.enable=false --user root --entrypoint <tool> web`).
- `odoo.conf`: `db_host`, `db_port`, `db_sslmode` y `dbfilter = ^<db_name>$`.
- Pre-flight: revisa el proxy configurado, sudo para `db_mode: vps` (bloqueante) y conectividad TCP a un PostgreSQL externo.

Archivos nuevos: `core/host_platform.py`, `core/instance/{defaults,external_db,vps_postgres,proxy_traefik}.py`,
`.github/workflows/tests.yml`. Modificados: `cli.py`,
`init_project.py`, `instance_cli.py`, `core/models/instance.py`, `core/instance/{config_manager,deployer_docker,db_seed,preflight}.py`,
`gui/api/instances.py`, `templates/instance/{docker-compose,odoo.conf}.jinja`.

## Pruebas y verificación

El repositorio contiene `tests/test_manex_fork.py`: los tres modos `db_mode` con Traefik, sintaxis de scripts,
compatibilidad nginx de lectura, inicialización por perfil y soporte macOS simulado. El workflow
`.github/workflows/tests.yml` configura pruebas en Ubuntu y macOS con Python 3.10 y 3.12, más una prueba de humo del CLI.
Estas pruebas no sustituyen un ensayo con Docker y el VPS de destino.
Consulta [Desarrollo y licencia](docs/desarrollo.md) para ejecutarlas desde un clon.

## Pendiente / limitaciones

- Verifica Docker, SSH, DNS, proxy y restauración de datos en stage antes de promover a producción.
- El formulario web (`rkd gui`) no muestra aún `proxy`/`db_mode`; usa los valores de `rkd init` para entornos nuevos y
  conserva los del archivo.
- El despliegue **nativo** (`type: native`) no cambia.
- Los tests originales del sdist no traen `conftest.py` ni snapshots, así que no se pueden ejecutar tal cual.

## Sincronizar con upstream

La base integrada está registrada en `UPSTREAM_VERSION` y el import puro se etiqueta `upstream-X.Y.Z`. Para una versión
nueva: descarga el sdist (`pip download rocketdoo==X --no-binary :all: --no-deps`), crea una rama desde la etiqueta
upstream vigente y reemplaza únicamente el código procedente del sdist. Integra mediante una rama de upgrade y un
`git merge` revisable; no rebases `main`.

## Licencia

LGPL-3.0, igual que el original (ver `LICENSE`). Se conserva el aviso de copyright de Horacio Montaño y las modificaciones
quedan documentadas aquí y en el historial de git.
