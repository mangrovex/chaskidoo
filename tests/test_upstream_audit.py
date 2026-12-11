"""Contract tests for the read-only Rocketdoo upstream audit (COMP-020..024)."""

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
VERSION_FILE = ROOT / "UPSTREAM_VERSION"
WORKFLOW_FILE = ROOT / ".github" / "workflows" / "upstream-audit.yml"
DEVELOPMENT_DOC = ROOT / "docs" / "desarrollo.md"


def _workflow():
    return yaml.safe_load(WORKFLOW_FILE.read_text())


def test_upstream_version_is_an_explicit_numeric_base():
    """COMP-020: the integrated Rocketdoo base has one unambiguous source."""
    version = VERSION_FILE.read_text().strip()
    assert version == "3.22.0"
    assert re.fullmatch(r"[0-9]+(?:\.[0-9]+){1,3}(?:[a-z]+[0-9]+)?", version)


def test_workflow_is_manual_with_one_required_target():
    """COMP-021/022: only a validated, explicit target starts an audit."""
    workflow = _workflow()
    dispatch = workflow[True]["workflow_dispatch"]
    assert set(dispatch["inputs"]) == {"target_version"}
    assert dispatch["inputs"]["target_version"]["required"] is True
    assert workflow["permissions"] == {"contents": "read"}


def test_workflow_downloads_both_sdists_and_extracts_safely():
    """COMP-021: comparison inputs are clean published sdists."""
    content = WORKFLOW_FILE.read_text()
    assert 'rocketdoo==$BASE_VERSION' in content
    assert 'rocketdoo==$TARGET_VERSION' in content
    assert content.count("--no-binary :all: --no-deps") == 2
    assert 'extractall(destination, filter="data")' in content
    assert "hashlib.sha256" in content


def test_workflow_reports_all_categories_as_an_artifact_without_mutation():
    """COMP-023: the only output is a retained added/removed/modified report."""
    content = WORKFLOW_FILE.read_text()
    assert all(f'("{category}",' in content for category in ("Added", "Removed", "Modified"))
    assert "actions/upload-artifact@v7" in content
    assert "audit/upstream-audit.md" in content
    forbidden = ("git push", "git commit", "git tag", "gh pr", "contents: write")
    assert not any(command in content for command in forbidden)


def test_documentation_integrates_with_merge_and_never_rebases_main():
    """COMP-024: published main history remains immutable."""
    content = DEVELOPMENT_DOC.read_text()
    assert "upstream/X.Y.Z" in content
    assert "upgrade/rocketdoo-X.Y.Z" in content
    assert "git merge upstream-X.Y.Z" in content
    assert "no se rebasa" in content
    assert "git rebase" not in content
