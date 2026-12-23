## ADDED Requirements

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

