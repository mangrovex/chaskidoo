# despliegue-proxy Specification

## Purpose

Define el proxy admitido para despliegues nuevos y la compatibilidad segura de lectura con configuraciones nginx creadas por versiones anteriores.

## Requirements

### Requirement: Traefik como proxy de proyectos nuevos
Chaskidoo MUST usar Traefik como único proxy seleccionable y generado al crear o configurar nuevos proyectos y entornos.

#### Scenario: Inicializar un proyecto nuevo
- **WHEN** una persona ejecuta `chk init`
- **THEN** el asistente no pregunta por nginx
- **AND** guarda Traefik como proxy predeterminado para futuros entornos

#### Scenario: Configurar una instancia nueva
- **WHEN** una persona ejecuta `chk instance init` para un entorno sin configuración previa
- **THEN** el asistente configura Traefik sin ofrecer nginx

#### Scenario: Usar opciones no interactivas
- **WHEN** una automatización consulta o utiliza las opciones de inicialización
- **THEN** nginx no aparece como valor válido para proyectos nuevos
- **AND** Traefik sigue disponible de forma reproducible

### Requirement: Lectura compatible de nginx heredado
Chaskidoo MUST poder cargar configuraciones existentes con `proxy: nginx` sin perder sus datos ni reescribirlas silenciosamente.

#### Scenario: Consultar una instancia heredada
- **WHEN** `.rkd/instance.yaml` contiene un entorno existente con `proxy: nginx`
- **THEN** los comandos de lectura y estado cargan la configuración correctamente
- **AND** identifican nginx como valor heredado que requiere migración

#### Scenario: Reabrir el asistente sobre nginx
- **WHEN** el asistente encuentra un entorno existente con `proxy: nginx`
- **THEN** conserva los datos del entorno hasta que la persona confirme una migración a Traefik
- **AND** no reemplaza ni elimina archivos remotos de nginx automáticamente

### Requirement: No generar ni instalar nginx
Los flujos soportados MUST NOT crear, instalar, actualizar ni recomendar configuración nginx nueva.

#### Scenario: Intentar una operación nginx heredada
- **WHEN** una persona invoca una operación que antes instalaba o regeneraba nginx
- **THEN** Chaskidoo termina sin modificar el VPS
- **AND** muestra una instrucción accionable para migrar el entorno a Traefik

#### Scenario: Generar artefactos de despliegue
- **WHEN** Chaskidoo renderiza una instancia nueva
- **THEN** los artefactos usan el modelo de red, etiquetas y certificados de Traefik
- **AND** no generan sitios, paquetes ni comandos de certbot para nginx
