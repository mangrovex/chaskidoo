## ADDED Requirements

### Requirement: Comando principal chk

La distribución `chaskidoo` MUST instalar `chk` como comando principal de la aplicación.

#### Scenario: COMP-001 Ejecutar chk instalado

- **WHEN** se instala el wheel de `chaskidoo` en un entorno Python aislado
- **THEN** el ejecutable `chk` está disponible
- **AND** `chk --help` termina correctamente

### Requirement: Versión pública 0.1.0

La primera distribución pública SHALL reportar la versión 0.1.0 tanto en sus metadatos como en la CLI.

#### Scenario: COMP-002 Consultar versión instalada

- **WHEN** se ejecuta `chk --version` desde el wheel instalado
- **THEN** la salida identifica Chaskidoo 0.1.0

