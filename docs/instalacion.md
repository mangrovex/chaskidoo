# Instalación

Chaskidoo necesita **Python 3.10 o superior** y **Docker** con el plugin `compose` en tu máquina.
Los servidores (VPS) donde despliegas deben ser Debian o Ubuntu con Docker.

=== "Linux"

    ```bash
    sudo apt update
    sudo apt install pipx rsync openssh-client
    pipx ensurepath
    pipx install chaskidoo
    ```

    `pipx` crea un entorno virtual exclusivo para Chaskidoo y publica el comando `chk` en tu `PATH`. Cierra y vuelve a
    abrir la terminal después de `pipx ensurepath` si `chk` todavía no aparece.

    Docker: sigue la guía oficial de Docker Engine para tu distribución y agrega tu usuario al grupo `docker`.

=== "macOS"

    ```bash
    brew install pipx
    pipx ensurepath
    pipx install chaskidoo
    ```

    Docker: Docker Desktop, OrbStack o Colima. `rsync` y `ssh` vienen con macOS.
    Detalles para Apple Silicon en [macOS](macos.md).

=== "Windows (WSL2)"

    Instala Docker Desktop con integración WSL2 y, dentro de tu distribución WSL:

    ```bash
    sudo apt install pipx rsync
    pipx ensurepath
    pipx install chaskidoo
    ```

Comprueba la instalación:

```bash
chk --version
```

!!! tip "Contraseña en lugar de llave SSH"
    Si un VPS se conecta con contraseña y no con llave, instala `sshpass`
    (`sudo apt install sshpass` o `brew install sshpass`). Con llaves SSH no hace falta.

## Desde el código fuente

```bash
git clone https://github.com/mangrovex/chaskidoo.git
cd chaskidoo
pipx install -e .
```

## Actualizar

```bash
pipx upgrade chaskidoo
```

## Ubuntu/Debian: `RECORD file not found`

Si instalas con `pip install chaskidoo` sobre el Python administrado por Ubuntu, puedes encontrar un error como este:

```text
ERROR: Cannot uninstall typing_extensions 4.10.0, RECORD file not found.
Hint: The package was installed by debian.
```

No es una incompatibilidad con Python 3.12 ni un wheel defectuoso de Chaskidoo. Ubuntu instaló `typing_extensions`
mediante APT y `pip` intenta actualizarlo porque las versiones actuales de Pydantic y FastAPI requieren una versión más
reciente. Los paquetes instalados por Debian no siempre incluyen el archivo `RECORD` que `pip` necesita para
desinstalarlos.

No elimines `python3-typing-extensions` y no uses `sudo pip`. Instala Chaskidoo de forma aislada:

```bash
sudo apt update
sudo apt install pipx
pipx ensurepath
pipx install chaskidoo
```

Si habías creado una instalación parcial con pip, no necesitas repararla para que funcione la instalación de `pipx`:
ambos entornos son independientes. La guía de empaquetado de Python también recomienda
[`pipx` para aplicaciones de línea de comandos](https://packaging.python.org/en/latest/guides/installing-stand-alone-command-line-tools/)
porque evita conflictos con dependencias del sistema.
