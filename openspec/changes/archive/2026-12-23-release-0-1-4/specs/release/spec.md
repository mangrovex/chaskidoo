# Publicación de paquetes

## Purpose

Definir la construcción y publicación inmutable de versiones de Chaskidoo en los índices públicos de paquetes Python.

## ADDED Requirements

### Requirement: Publicación inmutable y secuencial

La versión integrada con Rocketdoo 3.22.0 MUST publicarse como Chaskidoo 0.1.4, primero en TestPyPI y después en PyPI.

#### Scenario: REL-001 Evitar reemplazar 0.1.3

- **WHEN** 0.1.3 ya existe en ambos índices
- **THEN** el paquete declara una versión nueva 0.1.4
- **AND** no intenta reemplazar archivos publicados

#### Scenario: REL-002 Promover el mismo artefacto

- **WHEN** la construcción y validación terminan correctamente
- **THEN** el workflow publica los artefactos en TestPyPI
- **AND** solo después de ese éxito los publica en PyPI

#### Scenario: REL-003 Excluir archivos locales

- **WHEN** se prepara el commit y la etiqueta de release
- **THEN** el tarball local de Rocketdoo y los artefactos anteriores no se incluyen
