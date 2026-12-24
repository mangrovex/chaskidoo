# Spec Delta

## MODIFIED Requirements

### Requirement: Separación entre PostgreSQL local y de despliegue
Chaskidoo MUST generar PostgreSQL en Docker para todo entorno local y MUST limitar `container`, `vps` y `external` a la configuración por entorno de stage y producción. La preferencia indicada en `chk init` solo establece el valor sugerido que `chk instance init` permite confirmar.

#### Scenario: COMP-008 Inicializar local y configurar PostgreSQL del VPS
- **WHEN** una persona ejecuta `chk init --profile odoo19-ee --db-mode vps`
- **THEN** el Compose local conserva el servicio PostgreSQL en Docker
- **AND** la preferencia `vps` se guarda en `.rkd/instance_defaults.yaml`
- **AND** requiere confirmarla por entorno mediante `chk instance init` para escribir `.rkd/instance.yaml`

#### Scenario: Elegir PostgreSQL por entorno remoto
- **WHEN** una persona configura stage o producción mediante `chk instance init`
- **THEN** puede elegir `container`, `vps` o `external` independientemente para cada entorno
- **AND** la elección no modifica los servicios del Compose local

#### Scenario: Configurar PostgreSQL externo
- **WHEN** un entorno remoto selecciona `external`
- **THEN** el asistente solicita el host, puerto y modo SSL necesarios
- **AND** mantiene las credenciales fuera de los archivos versionados
