"""The .deb package: built from the source tree, root-only install folders."""

import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "packaging" / "debian" / "build.sh"


def test_package_keeps_install_folders_root_only() -> None:
    assert "chmod -R go-w /usr/lib/macify" in BUILD.read_text()


@pytest.mark.skipif(shutil.which("dpkg-deb") is None, reason="needs dpkg-deb")
def test_package_contains_the_app_and_its_helper(tmp_path: Path) -> None:
    subprocess.run(["bash", str(BUILD)], check=True, capture_output=True, cwd=ROOT)
    deb = max((ROOT / "dist").glob("macify_*_all.deb"), key=lambda p: p.stat().st_mtime)
    listing = subprocess.run(["dpkg-deb", "-c", str(deb)], check=True, capture_output=True, text=True).stdout
    for path in (
        "./usr/bin/macify",
        "./usr/lib/macify/macify/__main__.py",
        "./usr/lib/macify/macify/data/root/macify-root.sh",
        "./usr/lib/macify/macify/data/extension/macify-menubar@macify.dev/metadata.json",
        "./usr/share/applications/dev.macify.Macify.desktop",
    ):
        assert path in listing
    assert "__pycache__" not in listing
