# Set up Visuals

Start with the core package. It contains the common design workflow, six medium guides, an optional discovery script and the source credits. You can use the guides without Python, Node.js, a browser or a separate API key. To create files or test a running interface, give the agent access to the tools and project it needs.

## Install one copy

Choose one method. [Codex discovers skills](https://developers.openai.com/codex/skills/) in personal and project directories. Two folders named `visuals` can produce duplicate entries.

### From GitHub

1. Open [skills/visuals](../skills/visuals) in the GitHub repository and copy the folder URL. It should end in `/skills/visuals`.
2. In a Codex conversation, enter `$skill-installer install` followed by a space and the copied URL. This uses the [Codex skill installer](https://github.com/openai/skills).
3. Start a new conversation and type `$visuals`. Restart Codex if it hasn't picked up the change.

### From an extracted ZIP

Copy the folder that directly contains `SKILL.md`. Keep its `references`, `assets`, `agents` and `scripts` directories together with the license and credits.

| Scope | Final path to the entry file |
| --- | --- |
| Personal on macOS or Linux | `~/.agents/skills/visuals/SKILL.md` |
| Personal on Windows | `%USERPROFILE%\.agents\skills\visuals\SKILL.md` |
| One project | `.agents/skills/visuals/SKILL.md` under the project root |

For a personal installation on macOS or Linux, run this from the repository root or the directory containing the extracted `visuals` folder. It stops if the destination already exists.

```sh
(
  set -eu
  src=skills/visuals
  if [ ! -f "$src/SKILL.md" ]; then src=visuals; fi
  test -f "$src/SKILL.md"
  dest="$HOME/.agents/skills/visuals"
  mkdir -p "$HOME/.agents/skills"
  mkdir "$dest"
  cp -R "$src/." "$dest/"
)
```

On Windows, paste the personal path up to `skills` into File Explorer. Create any missing folders and copy `visuals` inside. For other [Agent Skills](https://agentskills.io/specification) clients, use their skill directory and invocation syntax. The examples in this repository use Codex.

## Check the installation

> Use $visuals to review this label for a booking form. The button reads “Continue” but immediately charges the card. Give me a clearer button label and say where the amount should appear. Do not edit files.

Expect a label that names the payment, the confirmed amount near the action and no invented price. If Codex can't find Visuals, check for an extra directory such as `visuals/visuals/SKILL.md`.

## Add the optional design tools

The [five dashboard examples](../README.md#five-dashboard-comparisons) show how Visuals applies design principles to existing layouts. Install only the tools you want. Follow each project's current instructions and inspect third-party scripts before running them. The commands here are separate from the core installation. They require network access and a compatible version of Node.js.

| Project | Setup for Codex |
| --- | --- |
| [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Use its current `ui-ux-pro-max-cli` package. With the CLI installed, `uipro init --ai universal --global` targets the personal skills directory. The search tools use Python 3. |
| [Taste](https://github.com/Leonxlnx/taste-skill) | Run `npx skills add Leonxlnx/taste-skill --skill design-taste-frontend -a codex -g`. For separate access to the writing skill, repeat with `--skill taste-copywriting`. |
| [Emil Kowalski](https://github.com/emilkowalski/skills) | Run `npx skills add emilkowalski/skills --skill emil-design-eng -a codex -g`. Add specialist skills from that project as needed. |
| [Hallmark](https://github.com/Nutlope/hallmark) | Run `npx skills add Nutlope/hallmark --skill hallmark -a codex -g`. Follow the project's browser setup for rendered checks. |

These examples use the upstream [skills CLI](https://github.com/vercel-labs/skills). The full browser workflow used Node.js 22 or later, Chrome and a local Puppeteer installation for Hallmark. Tool requirements may change.

From the installed `visuals` directory, run the following optional check.

```sh
python3 scripts/sources.py
```

On Windows you can use `py -3 scripts/sources.py`. The report has five entries because Taste Copywriting has a separate folder. A path means the expected files were found. A `null` means that the corresponding files are absent or the installed version has a different layout. The report also shows Node's path and whether Hallmark has its own Puppeteer package. It does not run the tools or launch a browser.

The script checks the skill's siblings, `$CODEX_HOME/skills` (default `~/.codex/skills`) and `~/.agents/skills`. Set `VISUALS_SOURCES` to an additional trusted parent directory to check it first. Keep the report local because it can contain your account name.

## Update or remove

Back up any local edits outside skill discovery directories. Replace the old `visuals` folder with the new one at the same location and repeat the check above. To uninstall, move that folder out of the discovery directory. Companion projects remain installed independently.

## When a check is unavailable

If the agent has only a screenshot, ask for a visual review. It can identify likely problems with hierarchy and spacing. Keyboard behavior, contrast over changing images, export fidelity and filter logic require access to the corresponding output or running app. Ask it to list unverified checks before accepting a result.
