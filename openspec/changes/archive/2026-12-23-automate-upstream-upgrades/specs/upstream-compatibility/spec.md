# Compatibilidad con Rocketdoo upstream

## Purpose

Definir cómo Chaskidoo identifica, audita e integra nuevas bases de Rocketdoo sin reescribir el historial público.

## ADDED Requirements

### Requirement: Versión upstream explícita

El repositorio MUST mantener en `UPSTREAM_VERSION` la versión de Rocketdoo que sirve como base integrada de Chaskidoo.

#### Scenario: COMP-020 Consultar la versión base

- **WHEN** una persona o automatización prepara una actualización de Rocketdoo
- **THEN** obtiene la versión base desde `UPSTREAM_VERSION`
- **AND** no necesita inferirla de la versión pública de Chaskidoo

### Requirement: Auditoría manual y no mutante

El repositorio MUST proporcionar un workflow manual que compare el sdist de la versión base con una versión objetivo
válida, usando únicamente permisos de lectura y sin modificar ramas, etiquetas ni pull requests.

#### Scenario: COMP-021 Auditar una versión objetivo

- **WHEN** un mantenedor ejecuta el workflow con una versión numérica de Rocketdoo
- **THEN** el workflow descarga los sdists base y objetivo desde el índice Python
- **AND** extrae los archivos con protección frente a recorridos de ruta

#### Scenario: COMP-022 Rechazar una versión inválida

- **WHEN** el input contiene caracteres ajenos a una versión numérica
- **THEN** el workflow termina antes de descargar o extraer paquetes

#### Scenario: COMP-023 Entregar el delta upstream

- **WHEN** termina correctamente la comparación
- **THEN** un artefacto contiene los archivos añadidos, eliminados y modificados
- **AND** el workflow no crea commits, ramas, etiquetas ni pull requests

### Requirement: Integración sin reescribir main

La documentación MUST indicar que cada importación vive en una rama y etiqueta upstream y se integra mediante merge en
una rama de actualización, sin rebasar la rama pública `main`.

#### Scenario: COMP-024 Preparar una actualización revisable

- **WHEN** el reporte fue revisado y se decide actualizar Rocketdoo
- **THEN** la importación pura se registra como `upstream/X.Y.Z` y `upstream-X.Y.Z`
- **AND** se mezcla en `upgrade/rocketdoo-X.Y.Z` para resolver y validar las adaptaciones de Chaskidoo
