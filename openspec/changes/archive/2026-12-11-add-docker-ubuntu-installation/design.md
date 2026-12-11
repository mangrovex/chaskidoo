# Diseño

## Decisiones

### D1. Repositorio oficial

La guía usa `https://download.docker.com/linux/ubuntu` y su clave GPG. Se descartan URLs traducidas y tutoriales de terceros como fuente normativa.

### D2. Operaciones conscientes

La retirada de paquetes conflictivos se presenta para revisión manual y no elimina `/var/lib/docker`.

### D3. Alcance de privilegios

Se explica que el grupo `docker` concede privilegios equivalentes a root y se enlaza la alternativa rootless.
