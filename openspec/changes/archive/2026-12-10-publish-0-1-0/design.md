# Diseño de publicación

## Contexto

El proyecto usa `setuptools` mediante `pyproject.toml` y declara cuatro entry points que apuntan a `rocketdoo.cli:main`.

## Objetivos

- Producir sdist y wheel reproducibles para 0.1.0.
- Comprobar la instalación y el comando `chk` fuera del árbol fuente.
- Comprobar los metadatos con una herramienta compatible con PyPI.

## No objetivos

- Rediseñar la CLI o renombrar el paquete Python interno `rocketdoo`.

## Decisiones

### D1. Probar el wheel construido

Se instalará el wheel en un entorno aislado y se ejecutará `chk --version`. Se descarta validar únicamente el entry point escrito en `pyproject.toml`, porque eso no detecta omisiones del artefacto.

### D2. Publicar los mismos archivos verificados

Los artefactos que superen las comprobaciones serán los que se suban a PyPI, sin reconstruir entre validación y publicación.

### D3. Recuperación manual si TestPyPI no reconoce su publicador

El flujo normal por tags mantiene TestPyPI como puerta obligatoria. Si TestPyPI rechaza repetidamente una identidad OIDC válida por no encontrar el publicador configurado, una ejecución manual puede omitir solo esa puerta, reconstruir y verificar los artefactos y publicarlos en PyPI mediante su publicador confiable. Se descarta usar tokens persistentes.

## Seguridad

Las credenciales de PyPI no se guardarán en el repositorio ni se imprimirán. Se preferirá publicación confiable o token introducido de forma interactiva.

## Riesgos y mitigaciones

- Publicación irreversible: inspeccionar versión, contenido y hashes antes de subir.
- Dependencias incompletas: instalar el wheel en un entorno limpio.

