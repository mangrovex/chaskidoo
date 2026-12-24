# configuracion-ide Specification

## Purpose

Define cómo cada proyecto elige un IDE soportado y recibe configuración reproducible de edición y depuración sin exponer estado personal.

## Requirements

### Requirement: Selección de IDE al inicializar
`chk init` MUST permitir elegir entre VS Code y PyCharm Community, y MUST aceptar la misma decisión de forma no interactiva para perfiles y automatización.

#### Scenario: Elegir IDE de forma interactiva
- **WHEN** una persona inicializa un proyecto sin indicar IDE
- **THEN** el asistente pregunta si desea VS Code o PyCharm Community
- **AND** genera únicamente la configuración correspondiente a la respuesta

#### Scenario: Inicializar un perfil sin interacción
- **WHEN** una automatización ejecuta `chk init --profile ...` con una opción de IDE válida
- **THEN** el proyecto se genera sin preguntas con la configuración del IDE indicado

#### Scenario: Conservar compatibilidad del CLI
- **WHEN** se inicializa un perfil sin opción de IDE
- **THEN** Chaskidoo usa un valor predeterminado documentado y estable
- **AND** la ejecución sigue siendo no interactiva

### Requirement: Proyecto compartible de PyCharm Community
La opción PyCharm Community MUST generar metadatos `.idea` suficientes para abrir el proyecto y MUST excluir archivos personales, credenciales, cachés y estado específico del equipo.

#### Scenario: Abrir un proyecto generado
- **WHEN** una persona selecciona PyCharm Community y abre el directorio generado
- **THEN** PyCharm reconoce la raíz del proyecto y sus fuentes Python compartidas
- **AND** no necesita versionar rutas absolutas del equipo que creó el proyecto

#### Scenario: Revisar archivos ignorados
- **WHEN** Git evalúa un proyecto generado para PyCharm
- **THEN** los archivos personales y de workspace de `.idea` quedan ignorados
- **AND** los archivos compartibles necesarios para el proyecto pueden versionarse

### Requirement: Depuración remota de Odoo en PyCharm Community
La configuración de PyCharm MUST proporcionar un flujo documentado para conectar el depurador Python al Odoo ejecutado en Docker usando el puerto de depuración del proyecto.

#### Scenario: Conectar el depurador
- **WHEN** Odoo está ejecutándose con el puerto de depuración publicado y la persona inicia la configuración de PyCharm
- **THEN** PyCharm puede conectar con el proceso Python del contenedor
- **AND** los mapeos de rutas permiten resolver el código del proyecto local

### Requirement: Configuraciones de IDE aisladas
Chaskidoo MUST evitar generar simultáneamente configuraciones activas de VS Code y PyCharm para un proyecto nuevo, salvo que la persona las añada después de la inicialización.

#### Scenario: Elegir PyCharm
- **WHEN** el IDE seleccionado es PyCharm Community
- **THEN** el scaffold no crea `.vscode/launch.json`
- **AND** crea la configuración `.idea` definida para Chaskidoo

#### Scenario: Elegir VS Code
- **WHEN** el IDE seleccionado es VS Code
- **THEN** el scaffold crea la configuración de depuración de VS Code
- **AND** no crea metadatos `.idea`
