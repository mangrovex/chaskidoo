# Mejorar descripción pública e instalación en Ubuntu

## Por qué

La descripción anterior enumeraba tecnologías sin explicar con claridad el resultado del producto. Además, instalar con pip sobre el Python de Ubuntu podía intentar reemplazar paquetes de Debian y fallar por falta de `RECORD`.

## Qué cambia

- Resumen y descripción larga orientados a crear, operar y desplegar entornos Odoo.
- `pipx` como instalación recomendada.
- Diagnóstico y recuperación del conflicto con `typing_extensions` administrado por APT.
- Versión 0.1.1 para distribuir metadatos nuevos e inmutables.

## Fuera de alcance

- Cambiar dependencias o separar la GUI en extras.
- Recomendar `--break-system-packages` o modificar paquetes del sistema.

## Impacto

- `pyproject.toml`, `README.md`, `docs/instalacion.md`.
- Sin cambios de licencia ni dependencias.
