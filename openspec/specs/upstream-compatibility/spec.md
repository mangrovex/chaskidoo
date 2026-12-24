# Compatibilidad con Rocketdoo upstream

## Purpose

Definir cómo Chaskidoo identifica, audita e integra nuevas bases de Rocketdoo sin reescribir el historial público.

## Requirements

### Requirement: Versión upstream explícita

El repositorio MUST mantener en `UPSTREAM_VERSION` la versión de Rocketdoo que sirve como base integrada de Chaskidoo.

#### Scenario: COMP-020 Consultar la versión base

- **WHEN** una persona o automatización prepara una actualización de Rocketdoo
- **THEN** obtiene la versión base desde `UPSTREAM_VERSION`
- **AND** no necesita inferirla de la versión pública de Chaskidoo

### Requirement: Auditoría manual y no mutante

El repositorio MUST proporcionar un workflow manual que compare el sdist de la versión base con una versión objetivo válida, usando únicamente permisos de lectura y sin modificar ramas, etiquetas ni pull requests.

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

La documentación MUST indicar que cada importación vive en una rama y etiqueta upstream y se integra mediante merge en una rama de actualización, sin rebasar la rama pública `main`.

#### Scenario: COMP-024 Preparar una actualización revisable

- **WHEN** el reporte fue revisado y se decide actualizar Rocketdoo
- **THEN** la importación pura se registra como `upstream/X.Y.Z` y `upstream-X.Y.Z`
- **AND** se mezcla en `upgrade/rocketdoo-X.Y.Z` para resolver y validar las adaptaciones de Chaskidoo

### Requirement: Importación verificable de Rocketdoo 3.22.0

La rama y etiqueta upstream MUST representar el sdist publicado de Rocketdoo 3.22.0 sin adaptaciones del fork.

#### Scenario: COMP-025 Reconstruir una etiqueta incorrecta

- **WHEN** la etiqueta existente no contiene el árbol del sdist 3.22.0
- **THEN** `upstream/3.22.0` y `upstream-3.22.0` se reemplazan por la importación pura verificada
- **AND** el tarball y sus metadatos generados no se versionan

### Requirement: Integración sin regresiones del fork

La integración MUST conservar macOS, la selección VS Code/PyCharm Community, repositorios Gitman privados, Odoo Enterprise y los modos PostgreSQL `container`, `vps` y `external`, a la vez que expone las APIs incorporadas por Rocketdoo 3.22.0. Las configuraciones nginx heredadas MUST seguir siendo legibles, pero nginx MUST NOT volver a habilitarse para proyectos nuevos.

#### Scenario: COMP-026 Resolver archivos modificados por ambas líneas

- **WHEN** un archivo cambió en Rocketdoo y en Chaskidoo
- **THEN** se parte de la implementación 3.22.0
- **AND** se portan encima únicamente las extensiones vigentes del fork

#### Scenario: COMP-027 Construir con un repositorio privado

- **WHEN** `gitman.yaml` declara una fuente SSH
- **THEN** el Dockerfile usa un montaje SSH de BuildKit
- **AND** la clave no queda copiada en la imagen

#### Scenario: Integrar cambios del inicializador upstream

- **WHEN** una actualización de Rocketdoo modifica el scaffold o el asistente inicial
- **THEN** Chaskidoo conserva la selección de IDE y el comportamiento específico de macOS
- **AND** PostgreSQL local continúa ejecutándose en Docker

#### Scenario: Integrar cambios de proxy upstream

- **WHEN** una actualización afecta modelos o asistentes de despliegue
- **THEN** Traefik continúa siendo la única opción para configuraciones nuevas
- **AND** `proxy: nginx` permanece aceptado únicamente para lectura y migración de configuraciones existentes

### Requirement: Marcador y árbol coherentes

`UPSTREAM_VERSION` MUST indicar `3.22.0` y el árbol versionado MUST excluir artefactos locales.

#### Scenario: COMP-028 Consultar la nueva base

- **WHEN** una persona lee `UPSTREAM_VERSION`
- **THEN** obtiene `3.22.0`

#### Scenario: COMP-029 Preparar un commit aislado

- **WHEN** termina la validación de compatibilidad
- **THEN** el commit contiene el merge, sus adaptaciones, documentación y OpenSpec
- **AND** no contiene el tarball, cachés, entornos virtuales, `egg-info`, `dist` ni otros cambios locales
