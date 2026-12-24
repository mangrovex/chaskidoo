# Proxy HTTPS con Traefik

Los proyectos y entornos nuevos de Chaskidoo usan únicamente **Traefik**. El servicio corre en Docker, comparte la
red externa `traefik-public` con Odoo y obtiene certificados de Let's Encrypt a partir de los labels del Compose.

```bash
chk instance traefik --env stage
chk instance deploy --env stage
```

`--traefik-dir` cambia el directorio remoto (por defecto `/opt/traefik`) y `--email` proporciona el correo de
Let's Encrypt. El dominio debe apuntar al VPS y los puertos 80/443 deben estar abiertos.

## Configuraciones nginx heredadas

Chaskidoo todavía puede **leer y mostrar** un entorno existente con `proxy: nginx`, pero lo considera heredado y
de solo lectura. Los comandos mutantes se detienen antes de renderizar, conectarse por SSH o cambiar el servidor.
`chk instance nginx` es solo un stub informativo: no instala paquetes ni borra archivos.

Consulta [Migrar nginx a Traefik](nginx-to-traefik.md). La retirada de los archivos nginx del VPS es siempre manual,
después de comprobar que Traefik sirve correctamente el dominio.
