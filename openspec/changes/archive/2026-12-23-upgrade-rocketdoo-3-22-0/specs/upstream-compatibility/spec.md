# Compatibilidad con Rocketdoo upstream

## ADDED Requirements

### Requirement: Importación verificable de Rocketdoo 3.22.0

La rama y etiqueta upstream MUST representar el sdist publicado de Rocketdoo 3.22.0 sin adaptaciones del fork.

#### Scenario: COMP-025 Reconstruir una etiqueta incorrecta

- **WHEN** la etiqueta existente no contiene el árbol del sdist 3.22.0
- **THEN** `upstream/3.22.0` y `upstream-3.22.0` se reemplazan por la importación pura verificada
- **AND** el tarball y sus metadatos generados no se versionan

### Requirement: Integración sin regresiones del fork

La integración MUST conservar Nginx, macOS, repositorios Gitman privados, Odoo Enterprise y los modos PostgreSQL
`container`, `vps` y `external`, a la vez que expone las APIs incorporadas por Rocketdoo 3.22.0.

#### Scenario: COMP-026 Resolver archivos modificados por ambas líneas

- **WHEN** un archivo cambió en Rocketdoo y en Chaskidoo
- **THEN** se parte de la implementación 3.22.0
- **AND** se portan encima únicamente las extensiones del fork

#### Scenario: COMP-027 Construir con un repositorio privado

- **WHEN** `gitman.yaml` declara una fuente SSH
- **THEN** el Dockerfile usa un montaje SSH de BuildKit
- **AND** la clave no queda copiada en la imagen

### Requirement: Marcador y árbol coherentes

`UPSTREAM_VERSION` MUST indicar `3.22.0` y el árbol versionado MUST excluir artefactos locales.

#### Scenario: COMP-028 Consultar la nueva base

- **WHEN** una persona lee `UPSTREAM_VERSION`
- **THEN** obtiene `3.22.0`

#### Scenario: COMP-029 Preparar un commit aislado

- **WHEN** termina la validación de compatibilidad
- **THEN** el commit contiene el merge, sus adaptaciones, documentación y OpenSpec
- **AND** no contiene el tarball, cachés, entornos virtuales, `egg-info`, `dist` ni otros cambios locales
