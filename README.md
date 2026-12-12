# AI Home Automation Beginner Manual

A privacy-first, beginner-friendly guide to automating home routines with AI: lights, reminders, shopping lists, and appliance rules. Built and published by Asdale Dynamics, LLC.

This manual walks non-technical readers through setting up a local home automation hub using only free tools. Nothing requires a cloud camera, a monthly subscription, or coding experience.

## Contents

- `docs/getting-started.md` — install Home Assistant OS and Ollama, create your first automation
- `docs/routines.md` — lighting schedules, spoken reminders, shared shopping list, appliance safety rules
- `docs/privacy.md` — local-first design, no cloud cameras, backups, network security
- `site/` — static HTML version of this manual for offline reading
- `automations/` — example Home Assistant automations and scripts
- `tests/` — offline validation tests for this repository

## Usage

### 1. Read the manual

Start with the getting started guide:

```bash
# View the getting started document
cat docs/getting-started.md
```

Or open the static HTML site in your browser:

```bash
# Open the HTML guide (Linux)
xdg-open site/index.html

# Open the HTML guide (macOS)
open site/index.html

# Open the HTML guide (Windows PowerShell)
ii site/index.html
```

### 2. Set up your Home Assistant hub

You need a spare computer or Raspberry Pi (4 GB RAM or more recommended), an Ethernet cable, and about two hours.

```bash
# On your workstation, download the BalenaEtcher flasher
# https://www.balena.io/etcher (download manually, then flash Home Assistant OS)

# Flash Home Assistant OS to a microSD card or USB drive with BalenaEtcher,
# insert it into your hub device, connect Ethernet, and power on.

# Open Home Assistant in your browser
open http://homeassistant.local:8123
```

If `homeassistant.local` does not resolve, find your hub's IP address from your router and use:

```bash
open http://<hub-ip-address>:8123
```

### 3. Install the local AI model

Home Assistant > Settings > Add-ons > Add-on Store > install Ollama. Start it, then in a terminal inside the Ollama add-on:

```bash
ollama pull phi3
```

### 4. Run the validation tests

This repository includes offline tests that verify the documentation structure and links:

```bash
# Create a virtual environment and install pytest
python3 -m venv .venv
source .venv/bin/activate
pip install pytest

# Run the test suite
python3 -m pytest tests/ -v
```

### 5. Build and run your routines

Copy the automation examples from `docs/routines.md` into Home Assistant > Settings > Automations & Scenes. Start with the wake-up lights routine, then add reminders, the shopping list, and appliance rules one at a time.

## Requirements

- A spare computer or Raspberry Pi (Raspberry Pi 4 or newer, 4 GB RAM recommended)
- Ethernet cable and home Wi-Fi router
- Home Assistant OS (free)
- Ollama add-on (free)
- Optional: smart lights, smart plugs, smart speakers that work with Home Assistant

## Project structure

```
ai-home-automation-guide/
├── idea.md                  # Product decision record
├── README.md                # This file (usage instructions)
├── LICENSE                  # MIT license
├── STATUS.md                # Build summary and verification results
├── docs/
│   ├── getting-started.md   # Step-by-step installation guide
│   ├── routines.md          # Lights, reminders, shopping list, appliance rules
│   └── privacy.md           # Privacy-first, no cloud cameras, local AI
├── site/
│   ├── index.html           # Static HTML entry point
│   ├── routines.html        # Routines chapter
│   └── privacy.html         # Privacy chapter
├── automations/
│   ├── wake_up_lights.yaml  # Example: weekday wake-up lighting
│   └── shopping_list.md     # Example: shared shopping list helper
└── tests/
    ├── __init__.py
    ├── conftest.py
    └── test_guide.py        # Offline documentation and link tests
```

## Credits

This manual is written and published by Asdale Dynamics, LLC, a beginner-friendly AI education, books, and tools company founded by Dylan Asdale, registered nurse and AI author. Dylan's book *The Massive AI Manual* and hub site dylanasdale.github.io explain AI "like a friend would": plain English, step by step, never condescending.

Asdale Dynamics, LLC (Indiana, formed October 2026) focuses on beginner-friendly AI education, local-first tools, and practical guides for individuals and small businesses.

Copyright (c) 2026 Asdale Dynamics, LLC

## License

MIT License. See LICENSE for details.
