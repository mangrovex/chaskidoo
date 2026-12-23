# Diseño

## D1. Activación exacta e idempotente

Una función pura respecto al resto del proyecto recibe la ruta del Dockerfile y reemplaza únicamente las dos líneas que
la plantilla de Chaskidoo emite comentadas: `COPY ./gitman.yaml ...` y `RUN gitman install ...`. Si ambas ya están
activas no escribe el archivo. Si falta alguna forma administrada, no añade instrucciones en una posición arbitraria.

Se descarta regenerar el Dockerfile porque podría sobrescribir personalizaciones posteriores a `chk init`.

## D2. Integración en el comando

`chk gitman init` activa el Dockerfile después de escribir `gitman.yaml`. El comando informa `updated`, `ok` o
`missing`; la ausencia de marcadores produce una advertencia, pero conserva el comportamiento existente de crear la
configuración y actualizar `odoo.conf`.

## D3. Cobertura

Las pruebas verifican activación, idempotencia, preservación del contenido ajeno y el flujo real del comando sobre el
Dockerfile generado por `init_from_profile`.
