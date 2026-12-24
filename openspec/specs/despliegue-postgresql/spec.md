# Despliegue de PostgreSQL

## Purpose

Definir la configuración segura de PostgreSQL para Odoo cuando la base de datos se ejecuta en el VPS o en un servicio externo.

## Requirements

### Requirement: PostgreSQL instalado en el VPS Ubuntu

La documentación MUST explicar cómo configurar y desplegar `db_mode: vps` con Chaskidoo y MUST proporcionar el proceso manual equivalente para Ubuntu mediante los paquetes de la distribución o el repositorio oficial PGDG.

#### Scenario: COMP-006 Preparar PostgreSQL en el VPS

- **WHEN** una persona decide ejecutar PostgreSQL directamente en el VPS Ubuntu
- **THEN** la guía muestra la configuración de `instance.yaml` y los comandos de despliegue
- **AND** describe instalación, servicio, rol, escucha, autenticación, firewall y verificación
- **AND** restringe el acceso a localhost y a las redes privadas de Docker

### Requirement: Conexión desde Odoo en Docker

La documentación MUST describir la configuración de Compose que conecta Odoo con PostgreSQL en el host y SHALL aclarar si el Dockerfile necesita cambios.

#### Scenario: COMP-007 Conectar el contenedor con PostgreSQL del host

- **WHEN** Odoo corre en Docker y PostgreSQL corre en el mismo VPS
- **THEN** la guía utiliza `host.docker.internal:host-gateway`
- **AND** documenta el secreto `pgpass` sin incluir credenciales reales
- **AND** indica que la imagen oficial de Odoo no requiere cambios en el Dockerfile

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
