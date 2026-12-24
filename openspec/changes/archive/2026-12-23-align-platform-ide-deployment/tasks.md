# Tasks

## 1. Selección y generación de IDE

- [x] 1.1 Añadir el valor canónico `ide` (`vscode`/`pycharm`), la pregunta interactiva y `chk init --ide`, verificando con pruebas CLI que perfiles sin opción sigan siendo no interactivos y usen el default documentado.
- [x] 1.2 Separar las plantillas de IDE del scaffold común y generar solo la elegida, verificando con pruebas de inicialización que VS Code no cree `.idea` y PyCharm no cree `.vscode/launch.json`.
- [x] 1.3 Incorporar plantillas `.idea` portables, configuración compartida de depuración remota y mapeos relativos, verificando su XML y snapshots para distintos nombres y puertos de proyecto.
- [x] 1.4 Añadir exclusiones de archivos personales de PyCharm en `.idea/.gitignore`, `.gitignore` y operaciones de pack/deploy, verificando que configuraciones compartibles permanezcan incluidas y secretos/workspace queden fuera.
- [x] 1.5 Documentar selección, requisitos y flujo de depuración para VS Code y PyCharm Community, verificando los ejemplos con las ayudas reales de `chk init`.

## 2. Plataformas de desarrollo

- [x] 2.1 Auditar y consolidar la detección macOS Intel/Apple Silicon en el contexto del generador, verificando con pruebas simuladas que solo Odoo sin ARM64 reciba `platform: linux/amd64`.
- [x] 2.2 Generalizar los nombres y mensajes del puerto de “VSC” a “Python Debug” sin cambiar compatibilidad ni default, verificando las ayudas, validación de puertos y snapshots existentes.
- [x] 2.3 Actualizar documentación y mensajes de macOS para Homebrew, Docker, Finder y dominios locales, verificando con `mkdocs build --strict` y pruebas de plataforma.

## 3. Traefik para configuraciones nuevas

- [x] 3.1 Separar proxies creables de valores heredados y fijar Traefik como default único, verificando que prompts, CLI, GUI y defaults nuevos nunca ofrezcan ni escriban nginx.
- [x] 3.2 Simplificar templates, deploy y preflight nuevos a la matriz de tres `db_mode` con Traefik, verificando compose y `odoo.conf` para `container`, `vps` y `external`.
- [x] 3.3 Retirar renderer, instalación y recomendaciones activas de nginx; conservar un stub heredado sin efectos laterales, verificando que `chk instance nginx` falle antes de SSH y explique la migración.
- [x] 3.4 Actualizar documentación de proxy, comandos y ejemplos para Traefik únicamente, verificando que no queden instrucciones que creen o instalen nginx.

## 4. Compatibilidad de lectura y migración nginx

- [x] 4.1 Mantener `proxy: nginx` aceptado al cargar configuraciones existentes y marcarlo como heredado en status, verificando lectura completa sin pérdida ni reescritura del YAML.
- [x] 4.2 Añadir guardas a todas las rutas mutantes para bloquear entornos nginx antes de render, red o SSH, verificando con dobles de prueba que no haya efectos remotos.
- [x] 4.3 Adaptar `instance init` y la API para conservar un entorno nginx hasta confirmación explícita de migración a Traefik, verificando que otros campos y secretos no cambien accidentalmente.
- [x] 4.4 Documentar el procedimiento manual de migración a Traefik y la política de no borrar nginx remoto, verificando que los mensajes CLI apunten a esa guía.

## 5. PostgreSQL local y de stage/producción

- [x] 5.1 Alinear textos, asistentes y GUI para presentar `container`, `vps` y `external` solo como opciones de stage/prod, verificando que `chk init --db-mode` guarde un default sin alterar el Compose local.
- [x] 5.2 Ampliar pruebas de `instance init` para elecciones independientes por entorno, PostgreSQL externo y secretos, verificando los tres modos con Traefik.
- [x] 5.3 Actualizar documentación PostgreSQL y ejemplos para separar explícitamente desarrollo local y despliegue, verificando enlaces y construcción estricta de MkDocs.

## 6. Integración y contrato upstream

- [x] 6.1 Actualizar pruebas de contrato, snapshots y fixtures para macOS, ambos IDEs, Traefik único y lectura nginx heredada, verificando la suite focalizada sin referencias contradictorias.
- [x] 6.2 Ejecutar la suite completa, ayudas de `chk`/`rkd`, instalación editable, OpenSpec estricto y `mkdocs build --strict`, registrando cualquier skip dependiente de Docker/nginx como infraestructura y no como éxito omitido.
- [x] 6.3 Construir wheel y sdist y ejecutar `twine check --strict`, verificando que las plantillas `.idea`, `.vscode` y reglas de exclusión correctas estén incluidas en los artefactos.

## Workflow follow-up

- Verificar el cambio contra sus especificaciones antes de archivarlo.
- Sincronizar las especificaciones principales y archivar el cambio solo después de que implementación y CI estén en verde.
