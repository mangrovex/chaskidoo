# Publicar Chaskidoo 0.1.0

## Por qué

La distribución `chaskidoo` todavía no existe en PyPI. La primera entrega pública debe ser instalable de forma aislada y exponer `chk` como comando principal.

## Debe existir

Sí. La documentación pública ya indica `pipx install chaskidoo` y utiliza `chk` en sus recorridos de instalación y uso.

## Qué cambia

- Validar el empaquetado de la versión 0.1.0.
- Validar el wheel en un entorno limpio.
- Publicar los artefactos verificados en PyPI.

## Fuera de alcance

- Nuevas funciones de la CLI.
- Cambios incompatibles en los alias `chaskidoo`, `rkd` y `rocketdoo`.

## Riesgos

- Una versión publicada en PyPI no puede reemplazarse con archivos distintos.
- El nombre podría ser registrado por otra persona antes de la publicación.
- Los archivos generados podrían omitir plantillas necesarias.

## Impacto

- Spec: `openspec/specs/distribucion-python/spec.md`.
- Código/configuración: metadatos de empaquetado y pruebas, solo si la validación descubre defectos.
- Dependencias/licencias: sin cambios previstos; LGPL-3.0-only.

