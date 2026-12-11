# Activar Gitman después de inicializar con un perfil

## Por qué

`chk init --profile` genera el Dockerfile local con las instrucciones de Gitman comentadas. Aunque `chk gitman init`
crea `gitman.yaml` y actualiza `addons_path`, la reconstrucción no descarga los repositorios porque el Dockerfile sigue
sin copiar la configuración ni ejecutar `gitman install`.

## Debe existir

Sí. El comando `chk gitman init` promete preparar repositorios externos y debe dejar el proyecto listo para que
`chk build --rebuild` los instale, independientemente de cómo se creó el proyecto.

## Qué cambia

- Activar automáticamente las instrucciones Gitman administradas del Dockerfile local.
- Hacer la operación idempotente y conservar todas las demás líneas del Dockerfile.
- Informar si el Dockerfile no contiene las instrucciones esperadas, sin inventar una estructura para un archivo ajeno.
- Añadir pruebas unitarias y del comando sobre un proyecto generado con `--profile`.
- Actualizar la guía para eliminar el paso manual.

## Fuera de alcance

- Reescribir Dockerfiles personalizados que no procedan de las plantillas de Chaskidoo.
- Cambiar el flujo Gitman de stage/prod.
- Añadir soporte SSH nuevo al Dockerfile local.

## Riesgos

- Una sustitución demasiado amplia podría descomentar instrucciones del usuario; se usan coincidencias exactas.
- Una ejecución repetida podría duplicar líneas; la operación distingue `updated`, `ok` y `missing`.

## Impacto

- `rocketdoo/core/gitman_config.py`, `rocketdoo/cli.py`, pruebas, documentación Gitman y versión 0.1.2.
- Sin dependencias nuevas ni cambios de licencia.
