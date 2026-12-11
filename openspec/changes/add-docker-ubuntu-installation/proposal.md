# Añadir instalación oficial de Docker Engine en Ubuntu

## Por qué

La guía de Chaskidoo exige Docker con Compose, pero actualmente remite al lector fuera del sitio sin ofrecer un recorrido verificable para Ubuntu.

## Debe existir

Sí. Ubuntu es una plataforma principal de Chaskidoo y Docker Engine es un prerrequisito directo.

## Qué cambia

- Añadir el procedimiento oficial mediante el repositorio APT de Docker.
- Cubrir paquetes conflictivos, clave GPG, repositorio, Engine, Buildx y Compose.
- Verificar el servicio y explicar el uso sin `sudo`.
- Advertir que el grupo `docker` concede privilegios equivalentes a root.

## Fuera de alcance

- Ejecutar la instalación en el equipo del usuario.
- Cubrir distribuciones derivadas no soportadas oficialmente por Docker.
- Configurar Docker rootless.

## Riesgos

- Eliminar paquetes conflictivos puede afectar una instalación Docker existente; la guía exige revisar el comando.
- El grupo `docker` amplía privilegios; la guía lo declara explícitamente.

## Impacto

- `docs/instalacion.md`.
- Sin cambios de código, dependencias Python ni licencia.

