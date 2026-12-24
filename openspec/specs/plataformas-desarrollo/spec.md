# plataformas-desarrollo Specification

## Purpose

Define las plataformas anfitrionas admitidas por Chaskidoo y el comportamiento portable que debe ofrecer el entorno local de desarrollo.

## Requirements

### Requirement: Desarrollo soportado en macOS
Chaskidoo MUST permitir crear y operar proyectos locales en macOS Intel y Apple Silicon, además de conservar el soporte existente para Linux y WSL2.

#### Scenario: Inicializar en un Mac
- **WHEN** una persona ejecuta `chk init` en macOS con Docker disponible
- **THEN** Chaskidoo genera un proyecto local ejecutable con Docker Compose
- **AND** muestra instrucciones propias de macOS para dependencias y resolución local cuando sean necesarias

#### Scenario: Ejecutar Odoo antiguo en Apple Silicon
- **WHEN** un Mac Apple Silicon inicializa un perfil cuya imagen de Odoo no ofrece arquitectura ARM64
- **THEN** el Compose generado solicita explícitamente la plataforma AMD64
- **AND** la ayuda explica la emulación necesaria sin alterar los proyectos de Linux o Mac Intel

### Requirement: VPS limitado a Linux compatible
El soporte de macOS MUST aplicarse al equipo de desarrollo y no SHALL presentar macOS como destino válido para el despliegue de instancias VPS.

#### Scenario: Configurar stage o producción
- **WHEN** una persona configura un destino de despliegue desde macOS
- **THEN** el asistente permite administrar un VPS Linux por SSH
- **AND** documenta que la instalación remota soportada sigue siendo Linux
