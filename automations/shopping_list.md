# Family Groceries shopping list helper

Create a shared shopping list that every household member can view and edit from the Home Assistant mobile app.

## Steps

1. In Home Assistant, go to Settings > Devices & Services > Helpers > Create Helper.
2. Choose "Shopping list" and name it "Family Groceries."
3. Open the Home Assistant app on your phone, tap Shopping List, and confirm "Family Groceries" appears.
4. Add items: milk, eggs, bread, and so on. Tap the checkbox when an item is bought.
5. On your dashboard, add a Shopping List card and select "Family Groceries" so everyone sees it at a glance.

## Example YAML (dashboard card)

Add this card to your dashboard in raw configuration mode:

```yaml
type: shopping-list
entities:
  - input_text.family_groceries
title: Family Groceries
```

Note: the shopping-list card type is provided by Home Assistant's frontend. If your version does not support it, use the built-in Shopping List from the app sidebar instead.

## AI-assisted list organization

Before your weekly grocery run, open Ollama in the Home Assistant sidebar and ask:

> "Organize this shopping list by grocery store section: milk, eggs, bread, chicken, apples, broccoli, toilet paper, detergent."

Copy the organized list to your phone. Because Ollama runs locally, your shopping data never leaves your home.

Published by Asdale Dynamics, LLC. Copyright (c) 2026 Asdale Dynamics, LLC.
