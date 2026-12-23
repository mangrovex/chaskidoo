# Automatizar la auditoría de actualizaciones upstream

## Por qué

Chaskidoo parte de Rocketdoo 3.14.1 y mantiene adaptaciones propias para Nginx, macOS, repositorios privados y Odoo
Enterprise. La documentación actual propone rebasar `main` sobre cada importación, lo que reescribiría el historial de
versiones ya publicadas y dificulta distinguir cambios upstream de resoluciones propias.

## Debe existir

Sí. El mantenimiento necesita una fuente explícita de la versión base y una auditoría reproducible antes de integrar
una actualización de Rocketdoo.

## Qué cambia

- Registrar la versión base en `UPSTREAM_VERSION`.
- Documentar ramas `upstream/X.Y.Z`, etiquetas `upstream-X.Y.Z` e integración mediante merge en una rama de upgrade.
- Añadir un workflow manual que compare los sdists base y objetivo de Rocketdoo.
- Publicar como artefacto un reporte de archivos añadidos, eliminados y modificados.
- Añadir pruebas estáticas de seguridad y contrato del workflow.

## Fuera de alcance

- Importar automáticamente la nueva versión en el repositorio.
- Resolver conflictos o abrir un pull request sin revisión humana.
- Descargar o distribuir código de Odoo Enterprise.
- Modificar la matriz funcional actual de Chaskidoo.

## Riesgos

- Un sdist malicioso podría intentar escribir fuera del directorio temporal; la extracción usa el filtro seguro de
  `tarfile` de Python 3.12.
- Una versión inválida podría alterar comandos del runner; el input se valida como versión numérica antes de usarlo.
- El reporte describe el delta upstream, pero no decide qué resolución conserva las capacidades de Chaskidoo.

## Impacto

- Nuevo archivo de versión, workflow, pruebas y guía de desarrollo.
- El workflow solo requiere `contents: read` y no modifica Git ni GitHub.
