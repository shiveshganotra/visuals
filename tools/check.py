"""Offline checks for docs, discovery, dashboard comparisons and clean ZIP installs."""
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from package import ROOT, SKILL, build, members


def links():
    roots = [ROOT / name for name in ("examples", "docs", "skills", ".github")]
    docs = list(ROOT.glob("*.md"))
    for directory in roots:
        docs.extend(directory.rglob("*.md"))
    for doc in docs:
        text = doc.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if link.startswith("https://"):
                continue
            file, _, fragment = link.partition("#")
            target = (doc.parent / file).resolve() if file else doc
            boundary = SKILL if doc.is_relative_to(SKILL) else ROOT
            assert target.is_relative_to(boundary) and target.exists(), (doc, link)
            if fragment:
                headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                assert fragment in [t.lower().replace(" ", "-") for t in headings], link
    print(f"Checked local links in {len(docs)} Markdown files.")


def check_dashboards():
    examples = ROOT / "examples"
    gallery = examples / "dashboards"
    names = {
        "admin": "AdminLTE 4",
        "flowbite": "Flowbite",
        "tabler": "Tabler",
        "kuma": "Uptime Kuma",
        "budget": "Actual Budget",
    }
    expected = {gallery / f"{slug}.png" for slug in names}
    assert set(examples.rglob("*.png")) == expected, "Check the five comparison images."
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    credits = (gallery / "NOTICES.txt").read_text(encoding="utf-8")
    for slug, name in names.items():
        path = gallery / f"{slug}.png"
        relative = path.relative_to(ROOT).as_posix()
        assert readme.count(f"]({relative})]({relative})") == 1, relative
        assert f"### {name}\n" in readme and f"{name} by " in credits, name
        with path.open("rb") as image:
            head = image.read(24)
        assert head.startswith(b"\x89PNG\r\n\x1a\n") and head[12:16] == b"IHDR", path
        width, height = struct.unpack(">II", head[16:24])
        assert width >= 1600 and width > height > 0, path
    print("Checked all five dashboard comparisons, full-size links and credits.")


def check_install():
    assert (SKILL / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes()
    entry = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
    assert "name: visuals\n" in entry and "description: " in entry and "license: MIT" in entry
    for path in re.findall(r'icon_\w+: "\./([^"]+)"', (SKILL / "agents/openai.yaml").read_text()):
        assert path in members()
    with TemporaryDirectory() as temp:
        home = Path(temp).resolve()
        target = home / ".agents/skills"
        first = build(home / "one")
        assert first.read_bytes() == build(home / "two").read_bytes()
        with ZipFile(first) as archive:
            assert archive.testzip() is None
            assert archive.namelist() == ["visuals/" + item for item in members()]
            archive.extractall(target)
        for item in members():
            assert (target / "visuals" / item).read_bytes() == (SKILL / item).read_bytes()
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(home / ".codex"))
        env.pop("VISUALS_SOURCES", None)

        def probe():
            result = subprocess.check_output(
                [sys.executable, str(target / "visuals/scripts/sources.py")], cwd=home, env=env)
            return json.loads(result)["sources"]

        assert not any(probe().values()), "An isolated core install should work without companions."
        (target / "hallmark").mkdir()
        (target / "hallmark/SKILL.md").touch()
        assert probe()["hallmark"] is None
        extra = home / "extra skills"
        env["VISUALS_SOURCES"] = str(extra)
        for file in ["SKILL.md", "scripts/sloplint.mjs", "references/flow.md"]:
            test_file = extra / "hallmark" / file
            test_file.parent.mkdir(exist_ok=True, parents=True)
            test_file.touch()
        assert probe()["hallmark"] == str(extra / "hallmark")
    print("Checked reproducible packaging, clean extraction and optional source discovery.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run checks without Python optimization.")
    links()
    check_dashboards()
    check_install()
