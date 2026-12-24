# Migrar nginx heredado a Traefik

Un entorno con `proxy: nginx` se conserva intacto hasta que decidas migrarlo. Chaskidoo no reescribe ni elimina la
configuración remota de nginx automáticamente.

1. Haz una copia de `.rkd/instance.yaml` y de los sitios/certificados del VPS.
2. Libera los puertos 80/443 deteniendo nginx durante una ventana de mantenimiento; conserva sus archivos.
3. Cambia explícitamente `proxy: nginx` por `proxy: traefik` en el entorno correspondiente.
4. Ejecuta `chk instance traefik --env <stage|prod>` y luego un despliegue con `--dry-run`.
5. Despliega y verifica el dominio, HTTPS y `/websocket`.
6. Solo entonces, y de forma manual, deshabilita o elimina el sitio nginx antiguo si ya no lo necesitas.

Si necesitas volver atrás, detén Traefik, restaura nginx y vuelve temporalmente a la copia anterior del YAML. Mientras
el valor sea `nginx`, Chaskidoo solo permitirá inspección y mostrará esta guía.
