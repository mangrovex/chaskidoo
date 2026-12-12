"""Shared fixtures omitted from the Rocketdoo 3.22.0 sdist."""

import shutil
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
PACKAGE_ROOT = REPO_ROOT / "rocketdoo"
TEMPLATES = PACKAGE_ROOT / "templates"


def _docker_available() -> bool:
    if shutil.which("docker") is None:
        return False
    try:
        return subprocess.run(["docker", "info"], capture_output=True, timeout=15).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


@pytest.fixture(autouse=True)
def _no_git_head(request, monkeypatch):
    if not request.module.__name__.endswith("test_history"):
        monkeypatch.setattr("rocketdoo.core.history.git_head", lambda root: "")


@pytest.fixture(scope="session")
def docker_available() -> bool:
    return _docker_available()


@pytest.fixture
def requires_docker(docker_available):
    if not docker_available:
        pytest.skip("Docker daemon not available")


@pytest.fixture
def project_dir(tmp_path, monkeypatch) -> Path:
    monkeypatch.chdir(tmp_path)
    return tmp_path


@pytest.fixture
def addons_tree(tmp_path) -> Path:
    addons = tmp_path / "addons"

    def module(name, *, installable=True, version="16.0.1.0.0", depends=("base",), extra=""):
        mod = addons / name
        mod.mkdir(parents=True)
        (mod / "__init__.py").write_text("")
        (mod / "__manifest__.py").write_text(
            "{\n"
            f"    'name': '{name.replace('_', ' ').title()}',\n"
            f"    'version': '{version}',\n"
            f"    'installable': {installable},\n"
            f"    'depends': {list(depends)!r},\n"
            f"{extra}"
            "}\n"
        )
        return mod

    module("sale_extension")
    module("stock_custom", depends=("base", "stock"))
    module("legacy_module", installable=False)
    plain = addons / "not_a_module"
    plain.mkdir(parents=True)
    (plain / "__init__.py").write_text("")
    excluded = addons / "sale_extension" / "tests"
    excluded.mkdir(parents=True)
    (excluded / "__manifest__.py").write_text("{'name': 'should be skipped'}\n")
    return addons


GREEN_REMOTE = {
    "reachable": "yes",
    "whoami": "deploy",
    "cpus": "4",
    "mem_kb": str(16 * 1024 * 1024),
    "path_writable": "yes",
    "free_kb": str(100 * 1024 * 1024),
    "sudo": "yes",
    "git": "yes",
    "docker_ok": "yes",
    "compose": "2.29.0",
    "traefik_attached": "yes",
    "traefik_running": "yes",
    "systemd": "yes",
    "repo_ok": ["git@github.com:odoo/enterprise.git"],
    "repo_fail": [],
}


@pytest.fixture
def green_preflight(monkeypatch):
    from rocketdoo.core.instance import preflight

    monkeypatch.setattr(preflight, "remote_facts", lambda *args, **kwargs: dict(GREEN_REMOTE))
    monkeypatch.setattr(preflight, "_agent_has_keys", lambda: True)
    monkeypatch.setenv("SSH_AUTH_SOCK", "/tmp/rkd-test-agent.sock")
