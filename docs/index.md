---
hide:
  - navigation
---

<div class="chk-hero" markdown>
![Chaskidoo](assets/chaskidoo-lockup-light.svg){ .light }
![Chaskidoo](assets/chaskidoo-lockup-dark.svg){ .dark }
</div>

# De tu máquina a producción

Documentación de **Chaskidoo 0.1.7** ([tag v0.1.7](https://github.com/mangrovex/chaskidoo/tree/v0.1.7)).

Los **chaskis** llevaban los mensajes del Tawantinsuyu por el Qhapaq Ñan, de relevo en relevo.
**Chaskidoo** hace lo mismo con tus módulos de Odoo: los lleva de tu máquina a **stage** y de stage a **producción**.

Es una herramienta de línea de comandos (`chk`) para crear entornos de desarrollo de Odoo con Docker y desplegar
instancias completas en un VPS, con PostgreSQL y proxy HTTPS configurados.

## Qué hace

- **Entorno local en minutos**: `chk init` genera el proyecto (Dockerfile, compose, `odoo.conf` y VS Code o PyCharm)
  para Odoo 15 a 20, Community o Enterprise. `chk up` lo levanta.
- **Despliegue a stage y producción**: `chk instance deploy` construye la imagen en el VPS, crea la base de datos,
  arranca Odoo y verifica que responde.
- **PostgreSQL donde lo necesites**: en un contenedor, instalado en el mismo VPS o en un servidor externo
  (RDS, Cloud SQL, servidor propio). [Ver opciones](despliegue/postgresql.md).
- **HTTPS con Traefik**, con certificados de Let's Encrypt. [Ver proxy](despliegue/proxy.md).
- **Linux, macOS y WSL2**, incluido Apple Silicon. [Ver macOS](macos.md).
- Repositorios de terceros con gitman, Mailpit para correo de pruebas, interfaz web (`chk gui`).

## Inicio rápido

```bash
pipx install 'chaskidoo==0.1.7'
chk --version
mkdir mi-proyecto && cd mi-proyecto
chk init --profile odoo19-ce --ide vscode --db-mode vps --proxy traefik
chk up -d       # Odoo en http://localhost:8069
chk status
```

Y cuando quieras publicar:

```bash
chk instance init                 # datos de stage y prod (VPS, dominio, base de datos)
chk instance deploy --env stage --dry-run
chk instance deploy --env stage
chk instance traefik --env stage  # HTTPS con Let's Encrypt
```

## Guía de Odoo 19 Enterprise en producción

La guía completa acompaña el recorrido desde el proyecto local hasta un VPS con HTTPS, PostgreSQL, módulos Enterprise
y addons propios. También cubre respaldos, restauración, actualización segura de módulos y operación cotidiana.

[Leer la guía en HTML](guias/odoo-19-enterprise-produccion.md){ .md-button .md-button--primary }
[Descargar en PDF](assets/downloads/odoo-19-enterprise-chaskidoo.pdf){ .md-button }

## Origen

Chaskidoo es un fork de [Rocketdoo](https://pypi.org/project/rocketdoo/) (Horacio Montaño / HDMSoft), mantenido por
Manuel Vega en [Manexware](https://www.manexware.com/) S.A. Se distribuye bajo la misma licencia, **LGPL-3.0**.
Los comandos `rkd` y `rocketdoo` siguen funcionando como alias de `chk`.
