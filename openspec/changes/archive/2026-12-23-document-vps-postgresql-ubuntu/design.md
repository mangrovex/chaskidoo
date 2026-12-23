# Diseño

La documentación separa la ruta administrada por Chaskidoo de la ruta manual. La primera es la recomendada y refleja el
comportamiento real de `vps_postgres.py` y `docker-compose.jinja`. La segunda permite auditar o reproducir la instalación
sin presentar la apertura pública del puerto como una opción válida.

La configuración manual usa el gateway del bridge de Docker, `host.docker.internal:host-gateway`, autenticación SCRAM y
un secreto `pgpass`. El Dockerfile queda fuera de la conexión porque esta se resuelve en tiempo de ejecución; únicamente
se menciona `postgresql-client` para imágenes personalizadas que no incluyan sus binarios.

La guía separa además los dos Compose que podrían confundirse: `chk init` genera el entorno local con un servicio `db`
incondicional, mientras `chk instance init` define el `db_mode` efectivo de stage/prod en `.rkd/instance.yaml`.
