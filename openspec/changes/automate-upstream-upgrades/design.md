# Diseño

## D1. Fuente de verdad de la base

`UPSTREAM_VERSION` contiene una sola versión PEP 440 simple, inicialmente `3.14.1`. Las ramas y etiquetas siguen las
convenciones `upstream/X.Y.Z` y `upstream-X.Y.Z`; el archivo cambia únicamente cuando una actualización queda integrada.

## D2. Comparación de distribuciones publicadas

Un `workflow_dispatch` recibe `target_version`, valida que tenga segmentos numéricos y descarga desde PyPI los sdists
de la versión base y objetivo con `pip download --no-binary :all: --no-deps`. Un script Python embebido extrae ambos
tarballs con `filter="data"`, calcula hashes SHA-256 relativos a la raíz del paquete y genera `upstream-audit.md` con
tres secciones: añadidos, eliminados y modificados.

Se descarta comparar directamente contra `main`: mezclaría el delta de Rocketdoo con todas las adaptaciones propias y
haría el reporte menos útil para preparar la importación pura.

## D3. Workflow deliberadamente no mutante

El job declara `permissions: contents: read`, no ejecuta `git push`, no crea ramas y solo publica el reporte como
artefacto. La importación y resolución ocurre después en una rama humana `upgrade/rocketdoo-X.Y.Z` mediante merge de la
etiqueta upstream; `main` nunca se rebasa.

## D4. Pruebas de contrato

Las pruebas validan la versión base, la estructura YAML, el input obligatorio, permisos de solo lectura, descarga de
ambas versiones, extracción segura, categorías del reporte, artefacto y ausencia de comandos mutantes.
