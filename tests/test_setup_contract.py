"""Docker and CI must follow the FCND-FixedWing README setup."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_fcnd_sim_dockerfile_downloads_readme_linux_release() -> None:
    text = (ROOT / "docker/fcnd_sim/Dockerfile").read_text(encoding="utf-8")
    assert "FCND-FlyingCar_Linux_64.zip" in text
    assert "udacity/FCND-FixedWing/releases/download/0.2.1" in text
    assert "cfcbce65244895468b33ffe8a5e58f936e552e36517da7032326563dfd6cb102" in text
    assert "gains.txt" in text


def test_python_images_install_udacidrone_from_readme_git() -> None:
    for rel in ("docker/sim_bridge/Dockerfile", "docker/ros_apps/Dockerfile"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert "udacity/udacidrone.git" in text
        script = (ROOT / "scripts/install_udacidrone.sh").read_text(encoding="utf-8")
        assert "4d0addf86055f622b313a977913ab5372fb11ac1" in script


def test_ci_unit_installs_udacidrone() -> None:
    text = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert "udacity/udacidrone.git" in text or "install_udacidrone.sh" in text
    assert "4d0addf86055f622b313a977913ab5372fb11ac1" in (
        ROOT / "scripts/install_udacidrone.sh"
    ).read_text(encoding="utf-8")
    assert "lint" in text
    assert "unit" in text
    assert "build" in text
    assert "autotune-dry" in text or "dry autotune" in text.lower() or "ci_dry_autotune" in text


def test_ci_keeps_non_gui_jobs_only() -> None:
    text = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    for job in ("lint:", "unit:", "autotune-dry:", "build:"):
        assert job in text
    for job in ("\n  e2e:", "\n  e2e-rl:", "\n  autotune:", "\n  retain:"):
        assert job not in text
    assert "continue-on-error: true" not in text
    assert "ci_live_blocked.sh" not in text
    assert "ghcr_retain.py" not in text


def test_ci_keeps_full_commit_image_tag() -> None:
    text = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert "scripts/ci_image_tags.sh" in text
    tags = (ROOT / "scripts/ci_image_tags.sh").read_text(encoding="utf-8")
    assert 'add_tag "${sha}"' in tags
    assert 'add_tag "${short}"' in tags
    assert 'add_tag "latest"' in tags


def test_px4_image_uses_custom_airframe_not_22001() -> None:
    docker = (ROOT / "docker/px4_sitl/Dockerfile").read_text(encoding="utf-8")
    airframe = (ROOT / "includes/px4_airframes/22010_mavlink_fcnd_plane").read_text(
        encoding="utf-8"
    )
    assert "22010" in docker
    assert "none_plane" not in docker
    assert "22001" not in docker
    assert "CA_SV_CS0_TYPE 15" in airframe
    assert "PX4_SIMULATOR:=" not in airframe
    assert "param set-default CA_SV_CS1_TYPE 3" in airframe
    entry = (ROOT / "docker/px4_sitl/entrypoint.sh").read_text(encoding="utf-8")
    assert "22010" in entry
    assert "4560" in entry
    assert "22001" in entry  # refused, not started
    docker_text = (ROOT / "docker/px4_sitl/Dockerfile").read_text(encoding="utf-8")
    assert "px4_sitl_nolockstep" in docker_text
    compose = (ROOT / "docker/compose.yaml").read_text(encoding="utf-8")
    assert 'PX4_SIM_SPEED_FACTOR: "1"' in compose
    assert "CLOCK_PORT" in compose
    assert '"4560:4560"' not in compose
    assert "EKF2_MULTI_IMU" in airframe
    params = (ROOT / "includes/px4_params/unity_plant.params").read_text(encoding="utf-8")
    assert "EKF2_MULTI_IMU 1" in params
