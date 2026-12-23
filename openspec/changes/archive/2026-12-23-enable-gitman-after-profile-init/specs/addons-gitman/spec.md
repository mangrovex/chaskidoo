# Addons personalizados con Gitman

## ADDED Requirements

### Requirement: Activación automática de Gitman en el Dockerfile local

`chk gitman init` MUST activar las instrucciones Gitman administradas en el Dockerfile local de un proyecto creado con
`chk init --profile`, sin modificar el resto del archivo.

#### Scenario: COMP-012 Activar Gitman después de usar un perfil

- **WHEN** una persona ejecuta `chk gitman init` en un proyecto creado con `chk init --profile`
- **THEN** el Dockerfile copia `gitman.yaml` dentro de la imagen
- **AND** ejecuta `gitman install` durante la construcción
- **AND** `chk build --rebuild` puede descargar los repositorios declarados

#### Scenario: COMP-013 Repetir la activación sin duplicados

- **WHEN** las instrucciones Gitman del Dockerfile ya están activas
- **THEN** una nueva activación no reescribe ni duplica líneas
- **AND** conserva sin cambios las demás personalizaciones del Dockerfile

#### Scenario: COMP-014 Encontrar un Dockerfile no administrado

- **WHEN** el Dockerfile no contiene las instrucciones activas ni comentadas que genera Chaskidoo
- **THEN** el comando conserva el archivo sin cambios
- **AND** muestra una advertencia que indica que debe configurarse manualmente
