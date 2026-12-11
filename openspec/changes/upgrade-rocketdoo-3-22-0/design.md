# Diseño

## D1. Importación pura

La rama y etiqueta upstream apuntan a un commit construido desde el contenido del sdist `rocketdoo-3.22.0`, excluyendo
solo metadatos generados como `rocketdoo.egg-info`. Ese commit no contiene adaptaciones de Chaskidoo.

## D2. Integración por capas

Los archivos modificados por ambas líneas usan Rocketdoo 3.22.0 como base. Encima se portan las extensiones del fork,
en lugar de conservar archivos completos de 3.14.1, para no ocultar APIs nuevas.

## D3. Compatibilidad

La validación separa las pruebas nuevas de upstream de la regresión propia del fork y después ejecuta la suite completa.
Las plantillas mantienen BuildKit con SSH agent para repositorios privados y conservan PostgreSQL en contenedor, VPS o
servidor externo, además de Nginx o Traefik.

El sdist 3.22.0 omite `tests/conftest.py`, `tests/__init__.py` y snapshots que sus propios tests importan. Chaskidoo
recupera el soporte compartido del repositorio oficial para que la matriz focalizada sea ejecutable. La corrida completa
es exploratoria: además de snapshots ausentes, activa integración Docker y depende del estado de redes del daemon local.

## D4. Árbol y aislamiento

El árbol versionado conserva la estructura Python esperada (`rocketdoo/`, `tests/`, `docs/`, `openspec/`) y excluye el
tarball, entornos virtuales, cachés, `egg-info` y `dist`. El commit final es el merge de la etiqueta corregida y solo
añade la resolución, el marcador y esta evidencia OpenSpec.
