# Distribución Python

### Requirement: Comando principal chk

La distribución `chaskidoo` MUST instalar `chk` como comando principal de la aplicación.

#### Scenario: COMP-001 Ejecutar chk instalado

- **WHEN** se instala el wheel de `chaskidoo` en un entorno Python aislado
- **THEN** el ejecutable `chk` está disponible
- **AND** `chk --help` termina correctamente

### Requirement: Versión pública

La distribución SHALL reportar la misma versión en sus metadatos y en la CLI.

#### Scenario: COMP-002 Consultar versión instalada

- **WHEN** se ejecuta `chk --version` desde el wheel instalado
- **THEN** la salida coincide con la versión de los metadatos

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
