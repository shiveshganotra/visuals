# Contributing to Visuals

A useful change starts with a design decision the skill gets wrong. Describe what the reader or operator was trying to do, show the problem with sample data and explain how to tell whether the change helps.

## Where to make a change

- Keep the [entry point](skills/visuals/SKILL.md) short. Put format-specific advice in the matching [guide](skills/visuals/references).
- Explain the evidence and limits of a new principle in [RESEARCH.md](RESEARCH.md). Credit the source in [CREDITS.md](skills/visuals/CREDITS.md) and preserve applicable notices.
- Add a short prompt and an observable check to [the examples](examples/README.md). Avoid turning a preference from one project into a rule for every format.
- Use your own or permitted assets. Remove private records, credentials, home directory paths and client information from examples and screenshots.

## Test a change

Run the checks from the repository root with Python 3.10 or later. They use the standard library.

```sh
python3 tools/check.py
python3 tools/package.py
```

The second command writes a standalone skill archive and a checksum to `build/`. Extract it and verify that `visuals/SKILL.md` sits exactly one directory below the extraction root.

For an instruction change, run the same prompt before and after. Hold source material and tools constant. Include a case where the new advice should *not* apply. For UI changes, report the screen sizes tested, the action completed and any tradeoff. For slides or print, inspect the export at its intended size. List anything you couldn't check.

## Pull requests

Keep a pull request focused on one problem. Include the prompt, what changed, the evidence and any new tool requirements. Report sensitive findings through the [security process](SECURITY.md).
