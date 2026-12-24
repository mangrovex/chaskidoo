# Proposal

## Why

Chaskidoo se presenta como un fork de Rocketdoo orientado a macOS y PyCharm, pero hoy el flujo de inicialización genera siempre configuración de VS Code y el despliegue nuevo sigue ofreciendo nginx. El contrato del producto debe reflejar de forma inequívoca sus plataformas, su selección de IDE y la separación entre PostgreSQL local y de stage/producción.

## What Changes

- Declarar macOS como plataforma de desarrollo soportada, manteniendo Linux y WSL2 donde ya funcionan.
- Preguntar durante `chk init` si el proyecto usará VS Code o PyCharm Community, y ofrecer una opción no interactiva equivalente para perfiles y automatización.
- Generar para PyCharm Community una configuración `.idea` compartible, una configuración de depuración remota de Odoo y reglas que excluyan archivos personales o específicos de cada equipo.
- Mantener PostgreSQL local siempre dentro de Docker; limitar `container`, `vps` y `external` a las decisiones de stage/producción.
- Dejar Traefik como único proxy seleccionable y generado para proyectos nuevos.
- **BREAKING**: retirar nginx de los asistentes, defaults, comandos recomendados y artefactos nuevos; los archivos existentes con `proxy: nginx` seguirán siendo legibles para diagnóstico y migración, sin generar ni instalar nueva configuración nginx.
- Actualizar CLI, GUI, plantillas, documentación y pruebas para expresar el mismo contrato.

## Capabilities

### New Capabilities

- `plataformas-desarrollo`: Plataformas admitidas y comportamiento específico de macOS para el desarrollo local.
- `configuracion-ide`: Selección reproducible entre VS Code y PyCharm Community y generación segura de sus archivos de proyecto y depuración.
- `despliegue-proxy`: Traefik como proxy de proyectos nuevos y lectura compatible de configuraciones heredadas con nginx.

### Modified Capabilities

- `despliegue-postgresql`: Reafirmar que PostgreSQL local siempre está en Docker y que los tres modos solo se eligen por entorno de stage/producción.
- `upstream-compatibility`: Sustituir la obligación de conservar nginx por la de conservar compatibilidad de lectura, macOS, selección de IDE y los tres modos PostgreSQL al integrar upstream.

## Impact

- CLI y asistentes: `rocketdoo/cli.py`, `rocketdoo/init_project.py`, `rocketdoo/instance_cli.py` y defaults de instancia.
- Modelos y despliegue: validación de `proxy`, compatibilidad de lectura, preflight, compose y API de instancias.
- Plantillas: `.vscode`, nuevos archivos `.idea`, configuraciones de depuración, `.gitignore` y empaquetado/scaffold.
- GUI: selección de IDE y eliminación de nginx de nuevas configuraciones.
- Documentación y ejemplos: macOS, instalación, primeros pasos, PostgreSQL y proxy.
- Pruebas y snapshots de inicialización, IDE, modelos, despliegue y compatibilidad heredada.
