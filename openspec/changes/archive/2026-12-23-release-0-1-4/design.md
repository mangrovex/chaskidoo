# Diseño

## D1. Versión inmutable

`pyproject.toml` declara 0.1.4 porque 0.1.3 ya existe en ambos índices. La etiqueta `v0.1.4` debe apuntar al commit de
release en `main` y activar `.github/workflows/release.yml`.

## D2. Publicación secuencial

El workflow construye una sola vez, valida los artefactos con Twine, publica en TestPyPI y permite PyPI únicamente si
el job de TestPyPI termina correctamente. Ambos jobs usan OIDC/Trusted Publishing.

## D3. Aislamiento

El commit contiene solo la versión y este cambio OpenSpec. El tarball `rocketdoo-3.22.0.tar.gz`, `dist/` y cualquier
otro archivo local quedan fuera del índice.
