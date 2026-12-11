## ADDED Requirements

### Requirement: Instalación oficial de Docker Engine en Ubuntu

La documentación de Chaskidoo MUST proporcionar un procedimiento basado en el repositorio APT oficial de Docker para instalar Engine, Buildx y el plugin Compose en Ubuntu.

#### Scenario: COMP-005 Preparar Ubuntu para Chaskidoo

- **WHEN** una persona prepara Ubuntu para ejecutar Chaskidoo
- **THEN** la guía configura la clave y el repositorio de `download.docker.com`
- **AND** instala `docker-ce`, `docker-ce-cli`, `containerd.io`, `docker-buildx-plugin` y `docker-compose-plugin`
- **AND** verifica Docker y advierte sobre los privilegios del grupo `docker`
