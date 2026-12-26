"""Build the uploadable Visuals skill from a clean allowlist, using only Python."""
import hashlib
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "visuals"


def members():
    paths = ["SKILL.md", "LICENSE", "CREDITS.md", "THIRD_PARTY_NOTICES.txt",
             "agents/openai.yaml", "scripts/sources.py", "assets/icon-64.png",
             "assets/icon-512.png"]
    paths.extend("references/" + name + ".md" for name in
                 ("apps", "data", "graphics", "layers", "posters", "slides", "web"))
    return sorted(paths)


def build(destination):
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', text, re.M)
    if not version:
        raise ValueError("Expected a three-part release version in SKILL.md")
    destination.mkdir(exist_ok=True, parents=True)
    output = destination / f"visuals-v{version[1]}.zip"
    with ZipFile(output, "w") as archive:
        for name in members():
            source = SKILL / name
            if source.is_symlink() or not source.resolve().is_relative_to(SKILL):
                raise ValueError(f"Unexpected source path {source}")
            info = ZipInfo("visuals/" + name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, source.read_bytes(), compress_type=ZIP_DEFLATED)
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    (destination / "SHA256SUMS.txt").write_text(
        f"{digest}  {output.name}\n", encoding="ascii", newline="\n")
    return output


if __name__ == "__main__":
    print(build(ROOT / "build"))
