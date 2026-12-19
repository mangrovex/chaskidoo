# Primeros pasos

## Crear un proyecto

```bash
mkdir cliente-erp && cd cliente-erp
chk init
```

El asistente pregunta:

1. Nombre del proyecto, versión de Odoo (15 a 20) y edición (Community o Enterprise).
2. Repositorios privados (llave SSH) y de terceros (gitman).
3. Versión de PostgreSQL, contraseña maestra, política de reinicio y puertos.
4. **Despliegue en VPS** (stage y prod; el entorno local no cambia):
    - ¿PostgreSQL en Docker, en el VPS o externo?
    - ¿Traefik o Nginx como proxy?

El proyecto local generado por `chk init` siempre contiene Odoo y PostgreSQL en Docker. Las respuestas del punto 4 no
modifican ese Compose local: se guardan en `.rkd/instance_defaults.yaml` y se proponen después en `chk instance init`
para stage y producción.

Sin preguntas, a partir de un perfil:

```bash
chk profiles list
chk profiles show odoo19-ce
chk init --profile odoo19-ce --db-mode vps --proxy nginx
```

En ese ejemplo, `--db-mode vps` significa «proponer PostgreSQL en el VPS al configurar stage/prod», no «quitar
PostgreSQL del Docker local». El flujo completo es:

```bash
chk up                    # desarrollo local: PostgreSQL en Docker
chk instance init         # confirma db_mode por cada entorno stage/prod
chk instance deploy --env stage
```

La decisión definitiva de cada despliegue se guarda en `.rkd/instance.yaml`.

## Levantar el entorno

```bash
chk up -d       # en segundo plano; sin -d queda en primer plano
chk logs -f odoo-cliente-erp
chk status      # estado de los contenedores
chk down        # detener y eliminar contenedores
```

Odoo queda en `http://localhost:8069` (o el puerto que elegiste). Tus módulos van en `addons/`.

## Edición Enterprise

Enterprise requiere una suscripción y acceso autorizado. Crea el proyecto con `odoo19-ee` y aporta el repositorio
`odoo/enterprise` de la misma versión en `enterprise/`; Chaskidoo lo monta y lo pone primero en `addons_path`, pero no
lo incluye ni lo descarga. Usa `chk gitman init` solo para repositorios externos de addons que quieras declarar.

## Interfaz web

```bash
chk gui --open
```

Abre una interfaz local para ver proyectos, contenedores, módulos e instancias. Sin `--open`, muestra la URL; esa URL
contiene un token local y no debe publicarse.

## Depuración con VS Code

El proyecto incluye `.vscode/launch.json`: Odoo arranca con `debugpy` escuchando en el puerto de depuración
(8888 por defecto). En VS Code, *Run and Debug* → *Attach*.
