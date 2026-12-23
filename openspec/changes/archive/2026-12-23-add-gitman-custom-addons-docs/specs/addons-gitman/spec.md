# Addons personalizados con Gitman

## Purpose

Definir la incorporación reproducible y segura de repositorios de addons personalizados en entornos locales y desplegados.

## ADDED Requirements

### Requirement: Repositorios de addons declarados con Gitman

La documentación MUST explicar cómo declarar repositorios de addons en `gitman.yaml`, descargarlos y añadir sus rutas al
`addons_path` de Odoo.

#### Scenario: COMP-009 Configurar addons personalizados

- **WHEN** una persona necesita instalar addons desde uno o más repositorios Git
- **THEN** la guía muestra `chk gitman init` y la estructura de `gitman.yaml`
- **AND** explica la relación entre `location`, `name` y `addons_path`
- **AND** indica que un cambio requiere reconstruir la imagen

### Requirement: Gitman en stage y producción

La documentación MUST mostrar cómo habilitar la misma configuración Gitman por entorno de despliegue.

#### Scenario: COMP-010 Desplegar addons en stage y producción

- **WHEN** los repositorios personalizados deben estar disponibles fuera del entorno local
- **THEN** la guía configura `use_gitman: true` y `gitman_config: gitman.yaml`
- **AND** incluye ensayo y despliegue para stage y producción
- **AND** recomienda validar primero en stage y usar una revisión estable en producción

### Requirement: Repositorios privados sin credenciales persistidas

La documentación MUST usar reenvío del agente SSH para repositorios privados y MUST advertir contra credenciales
embebidas en URLs, archivos del proyecto o imágenes Docker.

#### Scenario: COMP-011 Descargar un repositorio privado

- **WHEN** `gitman.yaml` contiene una URL SSH privada
- **THEN** la guía carga y verifica una llave de lectura mediante `ssh-agent`
- **AND** explica que Chaskidoo reenvía el agente durante la construcción
- **AND** prohíbe copiar la llave privada o escribir tokens en el repositorio
