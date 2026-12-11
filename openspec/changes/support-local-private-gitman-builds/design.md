# Diseño

## D1. Script auxiliar materializado desde la distribución

`generate_project` copia la plantilla estática `install_dependencies.sh` a la raíz del proyecto, tanto en el asistente
como en `init_from_profile`. Se descarta crear un archivo vacío porque ocultaría la lógica de instalación de requisitos
que ya distribuye Chaskidoo.

## D2. SSH efímero con BuildKit

La instrucción administrada de Gitman usa `RUN --mount=type=ssh` y `GIT_SSH_COMMAND` con
`StrictHostKeyChecking=accept-new`. La llave vive únicamente en el socket del agente y no entra en el contexto ni en
una capa. El mount es opcional para conservar los repositorios públicos y se proporciona con `--ssh default` solo
cuando `gitman.yaml` contiene una URL SSH.

## D3. Orquestación de los comandos locales

- `chk build` añade `--ssh default` al `docker build` directo.
- `chk build --rebuild` ejecuta primero `docker compose build --ssh default` y después `docker compose up -d`.
- `chk up` ejecuta el mismo build previo y luego el `up` solicitado.

Todos establecen `DOCKER_BUILDKIT=1`. Si falta `SSH_AUTH_SOCK`, detienen el proceso antes de invocar Docker. Los flujos
sin repositorios SSH conservan exactamente sus comandos actuales.

## D4. Compatibilidad de Dockerfiles administrados

El activador reconoce la instrucción Gitman anterior y la nueva. Al habilitar una plantilla antigua, actualiza solo
esa línea administrada a la forma segura con mount SSH; los Dockerfiles personalizados siguen sin reescribirse.
