"""Report installed Visuals sources without installing or running third-party code."""
from pathlib import Path
import json
import os
import shutil

REQUIRED = {
    "ui-ux-pro-max": ["scripts/search.py", "data/charts.csv", "references/quick-reference.md"],
    "design-taste-frontend": ["scripts/style.mjs", "scripts/look.mjs", "subskills/workspace/SKILL.md"],
    "taste-copywriting": [],
    "emil-design-eng": [],
    "hallmark": ["scripts/sloplint.mjs", "references/flow.md"],
}

def locate():
    home = Path.home()
    roots = [Path(__file__).resolve().parents[2],
             Path(os.environ.get("CODEX_HOME", home / ".codex")) / "skills",
             home / ".agents" / "skills"]
    if os.getenv("VISUALS_SOURCES"):
        roots.insert(0, Path(os.environ["VISUALS_SOURCES"]).expanduser())
    paths = {}
    for name, files in REQUIRED.items():
        paths[name] = next((str(root / name) for root in roots
                           if all((root / name / file).is_file() for file in ["SKILL.md", *files])), None)
    return paths

if __name__ == "__main__":
    paths = locate()
    hallmark = paths["hallmark"]
    print(json.dumps({"sources": paths, "node": shutil.which("node"),
                      "hallmark_local_puppeteer": bool(hallmark and
                        (Path(hallmark) / "node_modules/puppeteer-core/package.json").is_file())}, indent=2))
