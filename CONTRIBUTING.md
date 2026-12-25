# Contributing to Vacay Vitals

Start with a trip decision that could be improved. Reproduce it using fictional people, locations and dates. Leave out real names, passport and booking numbers, screenshots of documents, private chat links and medical details.

## Change the behavior

1. Add a minimal example to [tests/cases.json](tests/cases.json) with a stable ID, one mode, a prompt, expected behavior and failure conditions. Put tricky calculations in [the guide](tests/scenarios.md) as well.
2. Edit [SKILL.md](skills/vacay-vitals/SKILL.md). Keep it usable as a standalone prompt in both apps. Prefer checks that work across jurisdictions over hard-coded requirements. Give sources, dates and uncertainty the same weight in short answers as in full briefs.
3. For a new country, add the relevant official immigration and meteorological agencies to [the directory](skills/vacay-vitals/references/sources.md). Check that the links go to the right government or service. Keep prices and rules out of the directory.
4. Rebuild the installable ZIP and run the checks from the project root with Python 3.9 or later.

```sh
python3 tools/build.py
python3 tools/build.py --check
python3 -m unittest discover -s tests -v
```

The builder explicitly lists every file it publishes. Update its allowlist and the independent package test together if a resource is added. Keep the two copies of the mascot identical. No credentials or additional Python packages are needed.

## Review a change

Run a relevant prompt from [the scenarios](tests/scenarios.md) in a new chat. Note the host, web availability and which results you checked. For the website, open [docs/index.html](docs/index.html) and test keyboard selection, prompt edits and copying on narrow and wide screens. Prompt edits must stay in the browser.

Send a pull request with the behavior change, any official sources, results and remaining gaps. Include the rebuilt ZIP for changes to the packaged files. The workflow checks for stale downloads and produces a fresh installable artifact. It has read-only repository access on pull requests.

## Publish a version

For a release, a maintainer updates the three-part number in `VERSION` and the notes in `RELEASE.md`, rebuilds the ZIP, and merges the version change to main. The workflow compares the new version with the first parent of the main commit. A bump publishes a GitHub release for that commit with a ZIP and SHA-256 checksum. Keep the version bump in the final commit if rebasing multiple commits.

For a missed publication, run **Verify and package Vacay Vitals** from Actions on main and check the publish option. The workflow leaves existing releases untouched. For a correction, publish a new version. GitHub Pages serves the `docs` folder from main.
