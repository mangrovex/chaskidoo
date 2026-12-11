# Addons personalizados con Gitman

## ADDED Requirements

### Requirement: Proyecto de perfil construible con dependencias Gitman

`chk init --profile` MUST generar `install_dependencies.sh` junto con cada Dockerfile que lo copia.

#### Scenario: COMP-015 Inicializar un perfil con el script auxiliar

- **WHEN** una persona crea un proyecto mediante `chk init --profile`
- **THEN** `install_dependencies.sh` existe en la raíz del proyecto
- **AND** el Dockerfile puede copiarlo durante la construcción

### Requirement: Reenvío seguro del agente SSH en builds locales

`chk up` y `chk build` MUST usar BuildKit con el agente SSH cuando `gitman.yaml` declare al menos un repositorio por
SSH, sin copiar credenciales dentro del contexto o de la imagen.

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
