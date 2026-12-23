# Addons personalizados con Gitman

## Purpose

Definir la incorporación reproducible y segura de repositorios de addons personalizados en entornos locales y desplegados.

## Requirements

### Requirement: Repositorios de addons declarados con Gitman

La documentación MUST explicar cómo declarar repositorios de addons en `gitman.yaml`, descargarlos y añadir sus rutas al `addons_path` de Odoo.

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

La documentación MUST usar reenvío del agente SSH para repositorios privados y MUST advertir contra credenciales embebidas en URLs, archivos del proyecto o imágenes Docker.

#### Scenario: COMP-011 Descargar un repositorio privado

- **WHEN** `gitman.yaml` contiene una URL SSH privada
- **THEN** la guía carga y verifica una llave de lectura mediante `ssh-agent`
- **AND** explica que Chaskidoo reenvía el agente durante la construcción
- **AND** prohíbe copiar la llave privada o escribir tokens en el repositorio

### Requirement: Activación automática de Gitman en el Dockerfile local

`chk gitman init` MUST activar las instrucciones Gitman administradas en el Dockerfile local de un proyecto creado con `chk init --profile`, sin modificar el resto del archivo.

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

### Requirement: Proyecto de perfil construible con dependencias Gitman

`chk init --profile` MUST generar `install_dependencies.sh` junto con cada Dockerfile que lo copia.

#### Scenario: COMP-015 Inicializar un perfil con el script auxiliar

- **WHEN** una persona crea un proyecto mediante `chk init --profile`
- **THEN** `install_dependencies.sh` existe en la raíz del proyecto
- **AND** el Dockerfile puede copiarlo durante la construcción

### Requirement: Reenvío seguro del agente SSH en builds locales

`chk up` y `chk build` MUST usar BuildKit con el agente SSH cuando `gitman.yaml` declare al menos un repositorio por SSH, sin copiar credenciales dentro del contexto o de la imagen.

#### Scenario: COMP-016 Construir un repositorio privado con chk up

- **WHEN** `gitman.yaml` contiene una URL SSH y `SSH_AUTH_SOCK` está disponible
- **THEN** `chk up` ejecuta el build con `--ssh default` antes de levantar los servicios
- **AND** la llave privada permanece en el agente del host

#### Scenario: COMP-017 Construir un repositorio privado con chk build

- **WHEN** `gitman.yaml` contiene una URL SSH y `SSH_AUTH_SOCK` está disponible
- **THEN** `chk build` y `chk build --rebuild` pasan `--ssh default` al build correspondiente
- **AND** habilitan BuildKit para la instrucción `RUN --mount=type=ssh`

#### Scenario: COMP-018 Ejecutar sin agente SSH

- **WHEN** `gitman.yaml` contiene una URL SSH y `SSH_AUTH_SOCK` no está disponible
- **THEN** la CLI no inicia el build
- **AND** explica cómo iniciar el agente y cargar una llave

#### Scenario: COMP-019 Conservar builds públicos

- **WHEN** `gitman.yaml` no existe o solo contiene repositorios HTTPS públicos
- **THEN** `chk up` y `chk build` conservan su flujo sin exigir un agente SSH
