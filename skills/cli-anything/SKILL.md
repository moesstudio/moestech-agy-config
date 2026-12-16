---
name: cli-anything
description: >-
  Build stateful, agent-native CLI harnesses for any GUI application from its
  local source path or GitHub repository using the HKUDS/CLI-Anything harness
  methodology (Click CLI + REPL + --json output + tests + generated SKILL.md).
  Use when the user asks to turn a GUI app into a CLI, make software
  agent-native, run cli-anything, or refine/test/validate a cli-anything
  harness.
---

# CLI-Anything (Agent-Native Harness Builder)

Installed from `https://github.com/HKUDS/CLI-Anything` (`cli-anything-plugin`).

## CRITICAL: Read `HARNESS.md` First

Before building, refining, testing, or validating any CLI harness, **read [HARNESS.md](./HARNESS.md)** in this directory. It defines the complete 7-phase methodology, architecture standards, `cli_anything.<software>.*` namespace layout, REPL/JSON output conventions, and testing requirements.

## Workflows & Command Specs

Match the user's request to the corresponding command spec in `./commands/`:

- **Build a new CLI harness for a GUI app** (requires a local source path or GitHub repo URL): read [commands/cli-anything.md](./commands/cli-anything.md)
- **Refine or expand an existing harness**: read [commands/refine.md](./commands/refine.md)
- **Run and update tests for a harness**: read [commands/test.md](./commands/test.md)
- **Validate a harness against `HARNESS.md` standards**: read [commands/validate.md](./commands/validate.md)
- **List generated harnesses**: read [commands/list.md](./commands/list.md)

## Included Guides & Helper Tools

- **Guides** (`./guides/`): `auto-save-dry-run.md`, `filter-translation.md`, `mcp-backend.md`, `preview-methodology.md`, `pypi-publishing.md`, `session-locking.md`, `skill-generation.md`, `timecode-precision.md`
- **Helper scripts**:
  - [skill_generator.py](./skill_generator.py) + [templates/SKILL.md.template](./templates/SKILL.md.template)
  - [repl_skin.py](./repl_skin.py)
  - [preview_bundle.py](./preview_bundle.py)
