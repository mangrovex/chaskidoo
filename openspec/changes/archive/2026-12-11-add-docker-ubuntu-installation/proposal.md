# Añadir instalación oficial de Docker Engine en Ubuntu

## Por qué

La guía exigía Docker con Compose, pero no ofrecía un recorrido verificable para Ubuntu.

## Qué cambia

- Añadir el procedimiento oficial mediante el repositorio APT de Docker.
- Cubrir paquetes conflictivos, clave GPG, Engine, Buildx y Compose.
- Verificar el servicio y explicar el uso opcional sin `sudo`.
- Advertir que el grupo `docker` concede privilegios equivalentes a root.

## Fuera de alcance

- Ejecutar la instalación o configurar Docker rootless.
- Cubrir distribuciones derivadas no soportadas oficialmente.

## Impacto

- `docs/instalacion.md` y `distribucion-python` (COMP-005).
- Sin cambios de código, dependencias o licencia.
