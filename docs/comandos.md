# Comandos

`chk`, `chaskidoo`, `rkd` y `rocketdoo` son el mismo programa. Cada comando tiene ayuda con `--help`.

## Proyecto local

| Comando | Qué hace |
|---|---|
| `chk build` | Construye la imagen local |
| `chk ci init` | Genera un workflow de CI; `prepare` prepara el entorno y `modules` lista módulos |
| `chk del -i --dry-run` | Ensaya la eliminación de `.Identifier`; hay que indicar qué borrar |
| `chk deploy run --target NOMBRE` | Despliega módulos al destino configurado; no despliega una instancia completa |
| `chk deploy-config` | Gestiona esa configuración |
| `chk deploy-init` | Configura el despliegue de módulos |
| `chk deploy-list` | Lista los módulos detectados |
| `chk deploy-run` | Despliega módulos a un destino |
| `chk deploy-validate` | Valida módulos antes de desplegar |
| `chk docker` | Atajos de Docker |
| `chk down` | Detiene y elimina los contenedores |
| `chk gitman init` | Crea `gitman.yaml` y actualiza `addons_path`; consulta [Addons con Gitman](despliegue/addons-gitman.md) |
| `chk gui` | Interfaz web local |
| `chk help` | Ayuda detallada de un comando |
| `chk info` | Información del proyecto actual |
| `chk init` | Crea el proyecto local con PostgreSQL en Docker; `--ide` elige VS Code/PyCharm y `--db-mode` solo sugiere stage/prod |
| `chk logs -f CONTENEDOR` | Logs del contenedor indicado; sin nombre solo muestra un aviso |
| `chk mail` | Mailpit para correo de pruebas |
| `chk pack` | Empaqueta el entorno para compartirlo |
| `chk pause` | Pausa los contenedores |
| `chk profiles` | Combinaciones soportadas de Odoo, PostgreSQL y edición |
| `chk restart` | Reinicia los contenedores |
| `chk scaffold` | Genera la estructura base |
| `chk status` | Estado de los contenedores |
| `chk stop` | Detiene los contenedores |
| `chk traefik` | Traefik y dominios locales |
| `chk unpack` | Abre un entorno compartido por otra persona |
| `chk up` | Levanta el entorno (`docker compose up`) |

## Instancias (stage / prod)

| Comando | Qué hace |
|---|---|
| `chk instance init` | Configura stage/prod, permite confirmar `db_mode` por entorno y escribe `.rkd/instance.yaml` |
| `chk instance deploy --env stage\|prod` | Despliega; `--dry-run` solo verifica y genera |
| `chk instance nginx --env …` | Stub heredado: explica la migración y termina sin SSH ni cambios remotos |
| `chk instance traefik --env …` | Traefik en el VPS |
| `chk instance status` | Resumen de los entornos configurados |
| `chk instance import-db` | Reemplaza base y filestore; `--from-env` y `--file` son excluyentes |

`instance import-db` es destructivo para el destino: respalda, ensaya el flujo en stage y revisa `--help` antes de usarlo.
