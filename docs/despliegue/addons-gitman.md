# Addons personalizados con Gitman

Chaskidoo usa [Gitman](https://gitman.readthedocs.io/) para declarar repositorios Git de addons, descargarlos durante
la construcción de la imagen y añadirlos al `addons_path` de Odoo. El mismo `gitman.yaml` puede usarse en local, stage
y producción.

## 1. Crear `gitman.yaml`

Desde la raíz de un proyecto ya inicializado:

```bash
chk gitman init
```

El asistente solicita la URL, el nombre local y la rama o revisión de cada repositorio. Para Odoo 19 usa normalmente
la rama `19.0`. El resultado tiene esta estructura:

```yaml
location: external_addons
sources:
  - repo: https://github.com/mi-organizacion/odoo-addons.git
    name: odoo-addons
    rev: "19.0"
    type: git
    scripts:
      - sh /usr/lib/python3/dist-packages/odoo/install_dependencies.sh
default_group: ""
groups: []
```

`name` determina tanto la carpeta de descarga como la entrada que se añade a `addons_path`. Los módulos deben estar
directamente en la raíz de esa carpeta:

```text
odoo-addons/
├── manex_modulo_uno/
│   └── __manifest__.py
└── manex_modulo_dos/
    └── __manifest__.py
```

!!! warning "Repositorios con una carpeta `addons/` intermedia"
    Chaskidoo añade la raíz del repositorio al `addons_path`; actualmente no descubre automáticamente una ruta como
    `odoo-addons/addons`. En ese caso, coloca los módulos en la raíz o añade la subcarpeta manualmente al
    `addons_path` generado.

## 2. Entorno local

`chk gitman init` actualiza `config/odoo.conf` con una entrada como esta:

```ini
addons_path = /usr/lib/python3/dist-packages/odoo/extra-addons,/usr/lib/python3/dist-packages/odoo/external_addons/odoo-addons
```

`chk gitman init` activa automáticamente estas instrucciones en el `Dockerfile` local, incluso si el proyecto se creó
con `chk init --profile`:

```dockerfile
COPY ./gitman.yaml /usr/lib/python3/dist-packages/odoo/
RUN --mount=type=ssh GIT_SSH_COMMAND="ssh -o StrictHostKeyChecking=accept-new" gitman install -r /usr/lib/python3/dist-packages/odoo/
```

La plantilla actual ya contiene las instrucciones condicionales para Gitman y copia las dependencias necesarias; no
dupliques bloques `COPY`/`RUN`. La operación es idempotente: si ya están activas no las duplica ni reescribe el archivo.
Si el Dockerfile fue sustituido por uno personalizado y no contiene las instrucciones administradas por Chaskidoo, el
comando conserva el archivo y muestra una advertencia para que configures manualmente `COPY gitman.yaml` y
`RUN gitman install`.

Después descarga los repositorios reconstruyendo la imagen:

```bash
chk build --rebuild
chk status
```

Los proyectos creados con `chk init --profile` incluyen también `install_dependencies.sh`, que el Dockerfile copia
antes de ejecutar Gitman. Si un proyecto generado con Chaskidoo 0.1.2 o anterior falla con
`COPY ./install_dependencies.sh: file not found`, vuelve a ejecutar la inicialización con una versión corregida o copia
temporalmente ese archivo desde la plantilla de Chaskidoo a la raíz del proyecto.

Verifica dentro del contenedor:

```bash
docker compose exec web sh -lc 'grep ^addons_path /etc/odoo/odoo.conf'
docker compose exec web sh -lc 'ls -la /usr/lib/python3/dist-packages/odoo/external_addons'
```

## 3. Stage y producción

Durante `chk instance init`, responde **Sí** a `Use Gitman for third-party repos?` y conserva `gitman.yaml` como archivo
de configuración. El resultado debe incluir estas claves en cada entorno que necesite los addons:

```yaml
environments:
  stage:
    # ... conexión, dominio, PostgreSQL y proxy
    use_gitman: true
    gitman_config: gitman.yaml

  prod:
    # ... conexión, dominio, PostgreSQL y proxy
    use_gitman: true
    gitman_config: gitman.yaml
```

Ensaya primero y luego despliega:

```bash
chk instance deploy --env stage --dry-run
chk instance deploy --env stage
chk instance deploy --env prod --dry-run
chk instance deploy --env prod
```

En despliegues Docker, Chaskidoo copia `gitman.yaml` a la imagen, ejecuta `gitman install` y genera el `addons_path`
con entradas como:

```text
/opt/odoo/gitman/external_addons/odoo-addons
```

Stage usa `gitman install --force`, por lo que puede actualizar una descarga existente durante la construcción. Producción
no usa `--force`: fija una revisión estable en `rev` y prueba primero la misma configuración en stage.

## 4. Repositorios privados

Usa una URL SSH, nunca un token dentro de `gitman.yaml`:

```yaml
sources:
  - repo: git@github.com:mi-organizacion/odoo-addons-privados.git
    name: odoo-addons-privados
    rev: "19.0"
    type: git
```

Carga en el agente SSH una llave con acceso de lectura y verifica la conexión:

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
ssh-add -l
ssh -T git@github.com
```

Ejecuta `chk up`, `chk build` o el despliegue desde esa misma sesión. Chaskidoo detecta la URL SSH. En local,
`chk up` hace primero `docker compose build --ssh default`; `chk build` pasa el mismo agente al build directo o de
Compose. En stage/prod, `chk instance deploy` lo reenvía durante la construcción remota. Todos usan BuildKit y la llave
privada no se copia ni se guarda en el contexto, la imagen o el VPS.

Si aparece `SSH_AUTH_SOCK is not set`, el repositorio está configurado correctamente como SSH, pero el proceso actual
no tiene un agente disponible. Inícialo, carga la llave con `ssh-add` y ejecuta nuevamente el comando desde esa misma
terminal. Chaskidoo no solicita usuario y contraseña durante el build porque Docker no ofrece una entrada interactiva
segura para esas credenciales.

!!! danger "No incluyas credenciales en el repositorio"
    No escribas tokens en la URL, no copies llaves privadas al proyecto y no las agregues al Dockerfile. Para CI utiliza
    una llave de despliegue de solo lectura y configura el agente o secreto SSH del runner.

## 5. Dependencias de los addons

Las entradas generadas por Chaskidoo pueden ejecutar `install_dependencies.sh`. Si `gitman.yaml` contiene `scripts:`,
ese archivo debe existir en la raíz del proyecto; la verificación previa bloqueará el despliegue si falta. Revisa allí
las dependencias del sistema y de Python que requieran tus módulos antes de promover de stage a producción.

Cuando cambies una URL, rama o revisión, vuelve a construir o desplegar la imagen. Reiniciar solamente el contenedor no
descarga cambios del repositorio.
