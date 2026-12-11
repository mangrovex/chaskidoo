# Diseño

## Contexto

Ubuntu 24.04 instala `typing_extensions 4.10.0` mediante APT. Pydantic y FastAPI actuales requieren una versión posterior; pip no puede desinstalar el paquete de Debian sin `RECORD`.

## Decisiones

### D1. pipx como instalación principal

`pipx install chaskidoo` crea un entorno exclusivo y expone `chk` sin mezclar APT y pip. Se descarta `sudo pip` y `--break-system-packages`.

### D2. Descripción centrada en el resultado

El resumen presenta a Chaskidoo como framework CLI para Odoo 15–20; PostgreSQL y proxy quedan como capacidades detalladas.

### D3. Dependencias sin cambios

FastAPI, Pydantic y Uvicorn siguen siendo obligatorias porque sostienen `chk gui`. Separarlas requiere otra decisión de producto.

## Seguridad

La guía no elimina paquetes de Ubuntu ni fuerza escrituras en su Python administrado.
