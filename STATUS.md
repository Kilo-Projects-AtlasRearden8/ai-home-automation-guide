# Status: AI Home Automation Beginner Manual

## What was built

A beginner manual for automating home routines with AI (lights, reminders, shopping lists, appliance rules), published by Asdale Dynamics, LLC. All tools are free, local-first, and require no cloud cameras or subscriptions.

Files in this folder:

- `idea.md` — product decision record (VERDICT: BUILD)
- `README.md` — overview with a Usage section and copy-paste commands
- `LICENSE` — MIT License, copyright line "Copyright (c) 2026 Asdale Dynamics, LLC"
- `STATUS.md` — this file
- `docs/getting-started.md` — install Home Assistant OS and Ollama, create your first automation
- `docs/routines.md` — lighting schedules, spoken reminders, shared shopping list, appliance safety rules
- `docs/privacy.md` — local-first design, no cloud cameras, backups, network security
- `site/index.html` — static HTML entry point
- `site/routines.html` — static HTML routines chapter
- `site/privacy.html` — static HTML privacy chapter
- `automations/wake_up_lights.yaml` — example Home Assistant automation
- `automations/shopping_list.md` — shared shopping list helper
- `tests/test_guide.py` — offline validation tests (pytest)

## How to run it

Read the guide:

```bash
cat docs/getting-started.md
```

Or open the static HTML site:

```bash
xdg-open site/index.html      # Linux
open site/index.html          # macOS
```

Set up the hub (Home Assistant OS on a Raspberry Pi or spare PC), install the Ollama add-on, pull a local model:

```bash
ollama pull phi3
```

Run the offline test suite:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
python3 -m pytest tests/ -v
```

## Verification results

All 16 tests pass offline with Python 3.13 and pytest 9.1.1:

- 3 docs exist with 3000+ combined words
- 3 static HTML site files exist with working local links
- No stubs, TODOs, or placeholder content anywhere
- README has a Usage section with copy-paste commands
- LICENSE contains the exact copyright line "Copyright (c) 2026 Asdale Dynamics, LLC"
- README credits Asdale Dynamics, LLC
- idea.md contains VERDICT: BUILD
- No `.github/workflows` directory exists

No build step is required; this is a documentation project with Markdown, HTML, YAML, and Python tests.

## Known gaps

- Home Assistant and Ollama are external free tools; this repo does not include them and cannot test their runtime behavior offline
- Smart device examples assume hardware you already own; automations run in simulation until hardware is added
- Ollama model files (phi3, ~2.3 GB) must be downloaded separately on the hub device

Published by Asdale Dynamics, LLC (Indiana, formed October 2026). Copyright (c) 2026 Asdale Dynamics, LLC.
