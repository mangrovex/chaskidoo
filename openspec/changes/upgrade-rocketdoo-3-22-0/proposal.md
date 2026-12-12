# Integrar Rocketdoo 3.22.0

## Por qué

La primera etiqueta `upstream-3.22.0` no contenía el sdist publicado y el merge resultante no incorporó el código real
de Rocketdoo 3.22.0. La base debe reconstruirse desde el tarball verificable sin perder las capacidades propias de
Chaskidoo.

## Qué cambia

- Reconstruir `upstream/3.22.0` y `upstream-3.22.0` como importación pura del sdist.
- Repetir el merge sobre una rama de actualización.
- Adaptar las APIs nuevas de importación, historial, recursos y requisitos.
- Conservar Nginx, los tres modos PostgreSQL, macOS, Gitman privado y Odoo Enterprise.
- Actualizar `UPSTREAM_VERSION` y la referencia pública de la base.

## Fuera de alcance

- Publicar o subir la rama, la etiqueta o el commit.
- Distribuir código de Odoo Enterprise.
- Incluir el tarball local o artefactos de build en Git.
