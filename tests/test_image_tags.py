"""CI image tags keep commit hashes, latest on master, and git tags."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "ci_image_tags.sh"
SHA = "ca0ead9dd2917763c306a349221271b7cf2bcdf3"


def _run_tags(ref: str, sha: str = SHA, image: str = "sim_bridge") -> list[str]:
    env = os.environ.copy()
    env["GITHUB_SHA"] = sha
    env["GITHUB_REF"] = ref
    env["IMAGE_REGISTRY"] = "ghcr.io/parsakhaledi"
    env["CI_IMAGE_TAGS_SKIP_FETCH"] = "1"
    result = subprocess.run(
        ["bash", str(SCRIPT), image],
        cwd=ROOT,
        env=env,
        check=True,
        capture_output=True,
        text=True,
    )
    return [line for line in result.stdout.splitlines() if line]


def test_master_push_tags_latest_and_commit_hashes() -> None:
    tags = _run_tags("refs/heads/master")
    assert tags[:3] == [
        f"ghcr.io/parsakhaledi/sim_bridge:{SHA}",
        "ghcr.io/parsakhaledi/sim_bridge:ca0ead9",
        "ghcr.io/parsakhaledi/sim_bridge:latest",
    ]


def test_pull_request_build_omits_latest() -> None:
    tags = _run_tags("refs/pull/6/merge")
    assert f"ghcr.io/parsakhaledi/sim_bridge:{SHA}" in tags
    assert "ghcr.io/parsakhaledi/sim_bridge:ca0ead9" in tags
    assert "ghcr.io/parsakhaledi/sim_bridge:latest" not in tags


def test_git_tag_on_commit_is_an_image_tag(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init"], cwd=repo, check=True, capture_output=True)
    subprocess.run(
        ["git", "config", "user.email", "ci@example.test"],
        cwd=repo,
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "CI"],
        cwd=repo,
        check=True,
        capture_output=True,
    )
    (repo / "README").write_text("tag fixture\n", encoding="utf-8")
    subprocess.run(["git", "add", "README"], cwd=repo, check=True, capture_output=True)
    subprocess.run(
        ["git", "commit", "-m", "fixture"],
        cwd=repo,
        check=True,
        capture_output=True,
    )
    sha = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=repo,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    subprocess.run(["git", "tag", "v0.2.1"], cwd=repo, check=True, capture_output=True)

    env = os.environ.copy()
    env["GITHUB_SHA"] = sha
    env["GITHUB_REF"] = "refs/heads/master"
    env["IMAGE_REGISTRY"] = "ghcr.io/parsakhaledi"
    env["CI_IMAGE_TAGS_SKIP_FETCH"] = "1"
    result = subprocess.run(
        ["bash", str(SCRIPT), "fcnd_sim"],
        cwd=repo,
        env=env,
        check=True,
        capture_output=True,
        text=True,
    )
    tags = [line for line in result.stdout.splitlines() if line]
    assert f"ghcr.io/parsakhaledi/fcnd_sim:{sha}" in tags
    assert f"ghcr.io/parsakhaledi/fcnd_sim:{sha[:7]}" in tags
    assert "ghcr.io/parsakhaledi/fcnd_sim:latest" in tags
    assert "ghcr.io/parsakhaledi/fcnd_sim:v0.2.1" in tags


def test_ci_build_uses_resolved_tags_and_retain_does_not_delete() -> None:
    workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    retain = (ROOT / "scripts/ghcr_retain.py").read_text(encoding="utf-8")
    assert "scripts/ci_image_tags.sh" in workflow
    assert "steps.tags.outputs.tags" in workflow
    assert "packages: write" in workflow
    retain_job = workflow.split("retain:", 1)[1]
    assert "packages: write" not in retain_job
    assert "delete" not in retain.lower() or "does not" in retain.lower()
    assert "no packages are deleted" in retain
