# Diseño

## Decisiones

### D1. Usar únicamente el repositorio oficial

La guía usa `https://download.docker.com/linux/ubuntu` y la clave GPG oficial. Se descartan URLs traducidas y tutoriales de terceros como fuente normativa.

### D2. No automatizar operaciones destructivas

Los comandos se presentan para ejecución consciente. La eliminación de paquetes conflictivos no borra `/var/lib/docker`, pero debe revisarse antes de confirmarla.

### D3. Declarar el alcance de privilegios

Se explica que el grupo `docker` concede privilegios equivalentes a root y se enlaza la alternativa rootless.

