# Distribución Python

## Purpose

Definir el contrato de empaquetado, instalación y ejecución de la distribución Python de Chaskidoo.

## Requirements

### Requirement: Comando principal chk

La distribución `chaskidoo` MUST instalar `chk` como comando principal de la aplicación.

#### Scenario: COMP-001 Ejecutar chk instalado

- **WHEN** se instala el wheel de `chaskidoo` en un entorno Python aislado
- **THEN** el ejecutable `chk` está disponible
- **AND** `chk --help` termina correctamente

### Requirement: Versión pública coherente

La distribución pública MUST reportar la misma versión en sus metadatos y en la CLI instalada.

#### Scenario: COMP-002 Consultar versión instalada

- **WHEN** se instala el wheel de Chaskidoo 0.1.4 y se ejecuta `chk --version`
- **THEN** la salida identifica Chaskidoo 0.1.4

### Requirement: Instalación oficial de Docker Engine en Ubuntu

La documentación de Chaskidoo MUST proporcionar un procedimiento basado en el repositorio APT oficial de Docker para instalar Engine, Buildx y el plugin Compose en Ubuntu.

#### Scenario: COMP-005 Preparar Ubuntu para Chaskidoo

- **WHEN** una persona prepara Ubuntu para ejecutar Chaskidoo
- **THEN** la guía configura la clave y el repositorio de `download.docker.com`
- **AND** instala `docker-ce`, `docker-ce-cli`, `containerd.io`, `docker-buildx-plugin` y `docker-compose-plugin`
- **AND** verifica Docker y advierte sobre los privilegios del grupo `docker`

### Requirement: Instalación aislada en distribuciones Debian

La documentación de Chaskidoo MUST recomendar una instalación aislada que no modifique los paquetes Python administrados por Ubuntu o Debian.

#### Scenario: COMP-003 Instalar Chaskidoo en Ubuntu

- **WHEN** una persona instala Chaskidoo en Ubuntu o Debian
- **THEN** la guía principal utiliza `pipx install chaskidoo`
- **AND** explica que pipx crea un entorno aislado para la aplicación

### Requirement: Diagnóstico de paquetes administrados por APT

La guía de solución de problemas MUST explicar el conflicto cuando pip intenta desinstalar un paquete Python instalado por Debian sin archivo `RECORD`.

#### Scenario: COMP-004 Error al desinstalar typing_extensions

- **WHEN** la instalación muestra `Cannot uninstall typing_extensions` y `RECORD file not found`
- **THEN** la guía identifica la mezcla entre APT y pip como causa
- **AND** propone reinstalar Chaskidoo con pipx sin eliminar el paquete del sistema

