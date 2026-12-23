# Diseño

## Contexto

Ubuntu 24.04 incluye `typing_extensions 4.10.0` como paquete de Debian. Al instalar Chaskidoo en el mismo entorno global, las versiones actuales de Pydantic y FastAPI requieren una versión posterior. `pip` intenta desinstalar el paquete de Debian, pero este no tiene el archivo `RECORD` que pip necesita.

## Objetivos

- Explicar de forma breve qué hace Chaskidoo y cómo se empieza a usar.
- Evitar instalaciones que mezclen APT y pip.
- Dar una solución concreta al error observado en Python 3.12.3.

## No objetivos

- Alterar el resolvedor de pip o los paquetes de Ubuntu.
- Recomendar la eliminación de `python3-typing-extensions` del sistema.

## Decisiones

### D1. pipx como instalación principal

Se recomendará `pipx install chaskidoo`, porque crea un entorno virtual exclusivo y expone `chk` en el `PATH`. Se descarta `pip install --break-system-packages`: aunque puede superar PEP 668, sigue mezclando dependencias administradas por pip y APT.

### D2. Descripción centrada en el resultado

El resumen presentará a Chaskidoo como framework CLI para Odoo 15–20 y mencionará creación, operación y despliegue. Los detalles de PostgreSQL y proxy permanecerán en el cuerpo del README.

### D3. Mantener dependencias en esta iteración

FastAPI, Pydantic y Uvicorn se conservarán como dependencias obligatorias porque sostienen `chk gui`. Separarlas en un extra opcional requiere otra decisión de producto y pruebas de instalación adicionales.

## Seguridad

La documentación no pedirá `sudo pip`, no eliminará paquetes del sistema y no recomendará forzar cambios en el Python de Ubuntu.

