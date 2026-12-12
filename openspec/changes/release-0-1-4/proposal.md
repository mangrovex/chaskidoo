# Publicar Chaskidoo 0.1.4

## Por qué

La versión 0.1.3 ya está publicada y no puede reemplazarse. La integración de Rocketdoo 3.22.0 necesita una versión
nueva e inmutable para llegar a TestPyPI y PyPI.

## Qué cambia

- Actualizar la versión del paquete a 0.1.4.
- Construir y validar wheel y sdist desde `main`.
- Publicar primero en TestPyPI y después en PyPI mediante Trusted Publishing.

## Fuera de alcance

- Reemplazar o eliminar versiones anteriores.
- Incluir el tarball local de Rocketdoo o artefactos de compilaciones anteriores.
