# Spec Delta

## MODIFIED Requirements

### Requirement: Integración sin regresiones del fork
La integración MUST conservar macOS, la selección VS Code/PyCharm Community, repositorios Gitman privados, Odoo Enterprise y los modos PostgreSQL `container`, `vps` y `external`, a la vez que expone las APIs incorporadas por Rocketdoo 3.22.0. Las configuraciones nginx heredadas MUST seguir siendo legibles, pero nginx MUST NOT volver a habilitarse para proyectos nuevos.

#### Scenario: COMP-026 Resolver archivos modificados por ambas líneas
- **WHEN** un archivo cambió en Rocketdoo y en Chaskidoo
- **THEN** se parte de la implementación 3.22.0
- **AND** se portan encima únicamente las extensiones vigentes del fork

#### Scenario: COMP-027 Construir con un repositorio privado
- **WHEN** `gitman.yaml` declara una fuente SSH
- **THEN** el Dockerfile usa un montaje SSH de BuildKit
- **AND** la clave no queda copiada en la imagen

#### Scenario: Integrar cambios del inicializador upstream
- **WHEN** una actualización de Rocketdoo modifica el scaffold o el asistente inicial
- **THEN** Chaskidoo conserva la selección de IDE y el comportamiento específico de macOS
- **AND** PostgreSQL local continúa ejecutándose en Docker

#### Scenario: Integrar cambios de proxy upstream
- **WHEN** una actualización afecta modelos o asistentes de despliegue
- **THEN** Traefik continúa siendo la única opción para configuraciones nuevas
- **AND** `proxy: nginx` permanece aceptado únicamente para lectura y migración de configuraciones existentes
