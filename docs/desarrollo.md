# Desarrollo y licencia

## Contribuir

```bash
git clone https://github.com/mangrovex/chaskidoo.git
cd chaskidoo
python -m venv .venv && source .venv/bin/activate
pip install -e . pytest mkdocs-material
pytest tests/test_manex_fork.py
mkdocs serve          # documentación en http://127.0.0.1:8000
```

La integración continua ejecuta las pruebas en Ubuntu y macOS (Apple Silicon) con Python 3.10 y 3.12.

## Estructura

- `rocketdoo/` — el paquete (conserva el nombre de upstream para facilitar la sincronización).
- `rocketdoo/templates/instance/` — compose, Dockerfile y `odoo.conf` de stage/prod.
- `rocketdoo/core/instance/` — despliegue: verificaciones previas, PostgreSQL en el VPS, Nginx, Traefik, restauración.
- `assets/brand/` — icono y logotipo; `build_icons.py` los regenera.
- `docs/` — este sitio.

## Sincronizar con Rocketdoo

`UPSTREAM_VERSION` contiene la versión de Rocketdoo integrada actualmente. La versión de Chaskidoo es independiente:
una actualización de Rocketdoo no debe inferirse desde `pyproject.toml`.

### 1. Auditar una versión candidata

En GitHub Actions ejecuta manualmente **upstream audit**, introduce la versión objetivo —por ejemplo `3.15.0`— y
descarga el artefacto `rocketdoo-upstream-<base>-to-<objetivo>`. El reporte compara los dos sdists publicados y enumera
archivos añadidos, eliminados y modificados. El workflow tiene permisos de solo lectura: no crea ramas, commits, tags
ni pull requests.

### 2. Registrar la importación pura

Parte de la etiqueta upstream vigente, no de `main`:

```bash
base=$(tr -d '[:space:]' < UPSTREAM_VERSION)
git switch -c upstream/X.Y.Z "upstream-$base"
python -m pip download rocketdoo==X.Y.Z --no-binary :all: --no-deps
# reemplazar únicamente los archivos procedentes del sdist de Rocketdoo
git commit -m "chore: import rocketdoo X.Y.Z"
git tag upstream-X.Y.Z
```

La rama `upstream/X.Y.Z` debe contener solo el nuevo código original. No incorpores allí resoluciones para Nginx,
macOS, Gitman privado, Enterprise ni otras adaptaciones de Chaskidoo.

### 3. Integrar sin reescribir `main`

`main` contiene versiones públicas y **no se rebasa** sobre upstream. Prepara una integración revisable:

```bash
git switch main
git pull --ff-only
git switch -c upgrade/rocketdoo-X.Y.Z
git merge upstream-X.Y.Z
# resolver conflictos y ejecutar las pruebas
```

Al resolver, conserva y verifica al menos:

| Capacidad | Puerta de aceptación |
|---|---|
| Nginx | Configuraciones stage/prod, puertos separados, `nginx -t` y Certbot |
| macOS | CI en `macos-latest`, Apple Silicon, rsync BSD y emulación de Odoo 15–17 |
| Gitman privado | BuildKit `--ssh default`, error claro sin agente y ninguna llave dentro de artefactos |
| Odoo Enterprise | Modos `rsync` y `clone`, agente SSH y `enterprise` en `addons_path`, sin distribuir código propietario |
| Base de datos | Las combinaciones `container`, `vps` y `external` con Nginx y Traefik |
| Distribución | Wheel, sdist, Twine estricto e instalación aislada de `chk` |

Cuando el pull request de upgrade quede integrado, actualiza `UPSTREAM_VERSION` en ese mismo cambio y conserva la
etiqueta `upstream-X.Y.Z` como base de la siguiente auditoría.

## Licencia y créditos

Chaskidoo es software libre bajo la **GNU Lesser General Public License v3.0** (`LICENSE`), que se complementa con la
GNU GPL v3 (`COPYING`).

- Rocketdoo: © 2024-2026 Horacio Montaño, HDMSoft.
- Modificaciones de Chaskidoo: Manuel Vega · Manexware S.A. El historial de git documenta cada cambio.
