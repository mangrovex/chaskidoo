# Añadir guía de addons personalizados con Gitman

## Por qué

La referencia menciona `use_gitman` y `gitman_config`, pero no explica cómo declarar repositorios, incorporarlos al
`addons_path`, autenticar repositorios privados ni activar la misma configuración en stage y producción.

## Debe existir

Sí. La descarga reproducible de addons personalizados es parte del despliegue de una instancia Odoo y requiere una guía
segura para evitar credenciales embebidas en archivos o imágenes.

## Qué cambia

- Añadir una guía completa de `gitman.yaml` y `chk gitman init`.
- Explicar el `addons_path`, la estructura esperada del repositorio y la reconstrucción local.
- Documentar `use_gitman` y `gitman_config` para stage/prod.
- Cubrir repositorios privados mediante reenvío del agente SSH.
- Registrar las limitaciones actuales del Dockerfile creado con perfiles y de repositorios con módulos anidados.

## Fuera de alcance

- Cambiar el comportamiento de `chk gitman init` o las plantillas Docker.
- Añadir descubrimiento automático de subcarpetas dentro de repositorios Gitman.
- Configurar secretos de un proveedor CI específico.

## Riesgos

- Copiar una llave privada o un token dentro de la imagen expondría credenciales; la guía exige agente SSH.
- Una rama mutable en producción reduce reproducibilidad; la guía recomienda una revisión estable y promoción desde stage.

## Impacto

- Nueva página `docs/despliegue/addons-gitman.md` y enlaces de navegación y referencia.
- Sin cambios de código, dependencias ni plantillas.
