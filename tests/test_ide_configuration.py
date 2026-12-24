import zipfile
from pathlib import Path
from unittest.mock import patch

from click.testing import CliRunner

from rocketdoo.cli import main
from rocketdoo.core.pack import _create_zip


def test_init_help_documents_both_ides_and_stage_prod_database_modes():
    result = CliRunner().invoke(main, ["init", "--help"])
    assert result.exit_code == 0
    assert "--ide [vscode|pycharm]" in result.output
    assert "Stage/prod" in result.output
    assert "--proxy [traefik]" in result.output
    assert "nginx" not in result.output.lower()


def test_pack_keeps_shared_pycharm_files_and_excludes_personal_state(tmp_path):
    idea = tmp_path / ".idea"
    (idea / "runConfigurations").mkdir(parents=True)
    (idea / "runConfigurations" / "Odoo.xml").write_text("<component />")
    (idea / "modules.xml").write_text("<project />")
    (idea / "workspace.xml").write_text("personal")
    (idea / "tasks.xml").write_text("personal")
    archive = tmp_path.parent / f"{tmp_path.name}.zip"

    _create_zip(tmp_path, archive, [])

    with zipfile.ZipFile(archive) as packed:
        names = set(packed.namelist())
    assert ".idea/modules.xml" in names
    assert ".idea/runConfigurations/Odoo.xml" in names
    assert ".idea/workspace.xml" not in names
    assert ".idea/tasks.xml" not in names


def test_legacy_nginx_stub_never_resolves_auth_or_connects():
    with patch("rocketdoo.core.instance.ssh_utils.resolve_auth") as resolve_auth:
        result = CliRunner().invoke(main, ["instance", "nginx", "--env", "stage"])
    assert result.exit_code != 0
    assert "heredada" in result.output
    assert "ninguna conexión SSH" in result.output
    resolve_auth.assert_not_called()
