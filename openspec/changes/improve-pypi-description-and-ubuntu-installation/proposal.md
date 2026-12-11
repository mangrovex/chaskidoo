# Mejorar descripción pública e instalación en Ubuntu

## Por qué

La descripción actual de Chaskidoo enumera tecnologías, pero no explica con claridad que es un framework CLI independiente para crear, operar y desplegar entornos Odoo. Además, una instalación directa con `pip` sobre el Python administrado por Ubuntu puede intentar reemplazar paquetes de Debian y fallar al desinstalarlos por falta de `RECORD`.

## Debe existir

Sí. La distribución se instala como herramienta de línea de comandos y su documentación ya recomienda `pipx`; esa recomendación debe ser visible, explicar el motivo y cubrir el error observado.

## Qué cambia

- Mejorar el resumen de los metadatos de PyPI.
- Reescribir la introducción del README tomando como referencia funcional la presentación de Rocketdoo, sin copiarla literalmente.
- Documentar `pipx` como método recomendado en Ubuntu/Debian.
- Explicar el error de `typing_extensions` administrado por Debian y su recuperación segura.

## Fuera de alcance

- Cambiar las dependencias de ejecución o separar la GUI en extras.
- Publicar una nueva versión en PyPI.
- Eliminar compatibilidad con Python 3.10–3.12.

## Riesgos

- Los metadatos de una versión ya publicada son inmutables; el nuevo texto aparecerá en la siguiente versión.
- Recomendar `--break-system-packages` ocultaría el conflicto en lugar de aislar la aplicación, por lo que no se recomendará.

## Impacto

- Specs: `distribucion-python`.
- Archivos: `pyproject.toml`, `README.md`, `docs/instalacion.md`.
- Dependencias y licencia: sin cambios.

