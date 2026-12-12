# Routines: Lights, Reminders, Shopping Lists, and Appliance Rules

This chapter turns your Home Assistant hub into a working home manager. You will build four kinds of routines: lighting schedules, spoken reminders, a shared shopping list, and appliance safety rules. Each routine includes exact steps, copy-paste configuration, and a test you can run to confirm it works. All examples are from Asdale Dynamics, LLC and are designed for beginners.

## Routine 1: Lights that follow your day

Lighting is the easiest place to start because smart bulbs and plugs are affordable and respond instantly. You will build three lighting routines:

- Wake-up lights: bedroom lights gradually brighten at 7:00 am on weekdays
- Away mode: all lights turn off when everyone leaves the house
- Sunset lights: porch and living room lights turn on at sunset and off at 11:00 pm

### Prerequisites

Add at least one smart light or smart plug to Home Assistant. Go to Settings > Devices & Services and follow the integration setup for your brand. Note the entity name of each light, for example `light.bedroom_lamp` or `light.porch_light`. You will use these names in the automations below.

### Wake-up lights

A gentle light wake-up is gentler than a loud alarm, especially in winter when it is still dark at 7:00 am.

1. Go to Settings > Automations & Scenes > Add Automation.
2. Name it "Weekday wake-up lights."
3. Set the trigger to Time at 07:00, Monday through Friday.
4. Add an action: Call service > Light: Turn on. Choose your bedroom light entity. Set brightness to 10 percent and, if your bulb supports it, color temperature to a warm white.
5. Add a second action: Wait 15 minutes.
6. Add a third action: Call service > Light: Turn on. Set brightness to 100 percent.
7. Save and turn the automation on.

Test it: on the next weekday morning, your bedroom should be softly lit at 7:00 am and fully bright by 7:15 am.

### Away mode

You do not want to walk through every room turning off lights when you leave. This automation does it for you.

Home Assistant tracks whether anyone is home using the Home Assistant mobile app or your router. First, set up presence:

1. Install the Home Assistant app on each family member's phone.
2. Log in with your Home Assistant account and enable location tracking.
3. In Home Assistant, go to Settings > People and confirm each person appears with a home/away status.

Now create the automation:

1. Add an automation named "Turn off lights when away."
2. Trigger: Home changes from "home" to "not_home" for any person.
3. Condition (optional): Wait until no person is home for ten minutes, so a quick trip outside does not plunge the house into darkness.
4. Action: Call service > Home Assistant: Turn off all lights. Alternatively, list each light entity individually.
5. Save and enable.

Add a companion automation to turn lights back on when someone returns:

1. Trigger: Any person changes from "not_home" to "home."
2. Action: Call service > Light: Turn on the entry light and kitchen light.

### Sunset lights

Outdoor lights should follow the sun, not a fixed clock, because sunset changes through the year.

1. Add an automation named "Porch light at sunset."
2. Trigger: Sun > Sunset.
3. Action: Call service > Light: Turn on. Choose `light.porch_light` (or your outdoor light). Set brightness to 100 percent.
4. Add a second automation named "Porch light off at bedtime."
5. Trigger: Time at 23:00 every day.
6. Action: Call service > Light: Turn off `light.porch_light`.

## Routine 2: Spoken reminders

Reminders help with medication, meals, appliance checks, and anything else easy to forget in a busy household. This guide uses Home Assistant's notification system to send spoken announcements to smart speakers and push notifications to phones.

### Set up notifications

1. Go to Settings > Devices & Services > Notification Services.
2. Enable the Home Assistant mobile app notification service for each phone.
3. If you have smart speakers compatible with Home Assistant (such as Google Nest or Amazon Alexa through the official integrations), add them under Settings > Devices & Services.

### Medication reminder

Example: remind a caregiver to give evening medication at 8:00 pm daily.

1. Add an automation named "Evening medication reminder."
2. Trigger: Time at 20:00, every day.
3. Action: Create notification > Send a message to your phone. Message: "Time for evening medication. Please check the pill organizer."
4. If you have a smart speaker, add a second action: Call service > Notify: Speak the same message through your speaker.

Test it: wait for 8:00 pm and confirm the notification appears on your phone and, if configured, is spoken aloud.

### Slow cooker check

Example: remind you to check dinner at 5:45 pm on weekdays.

1. Trigger: Time at 17:45, Monday through Friday.
2. Message: "Dinner reminder: check the slow cooker and set the table."

### Bedtime routine reminder

1. Trigger: Time at 21:30, every day.
2. Message: "Bedtime routine: lock doors, turn off stove, set alarm."

### Customizing reminder text with Ollama

You can ask your local Ollama model to rewrite reminder messages in a tone your family prefers. Open Ollama in the Home Assistant sidebar and ask:

> "Rewrite this medication reminder to be gentle and encouraging for an elderly parent: Time for evening medication."

Copy the revised text into your automation message field. Because the model runs locally, no health information leaves your home.

## Routine 3: Shared shopping list

Paper shopping lists get lost. Phone notes are hard to share. Home Assistant includes a shopping list that every household member can view and edit from their phone.

### Create the list

1. In Home Assistant, go to Settings > Devices & Services > Helpers > Create Helper.
2. Choose "Shopping list" and name it "Family Groceries."
3. Open the Home Assistant app on your phone, tap the shopping list icon, and confirm the list appears.

### Add items

Any family member can:

- Open the Home Assistant app > Shopping List > Family Groceries
- Tap "Add item" and type "milk"
- Tap the checkbox when the item is bought

### Show the list on your dashboard

1. Go to Dashboard > Edit Dashboard > Add Card > Shopping List.
3. Select "Family Groceries" and place the card where everyone sees it, such as the top of the Home view.

### Automatic list announcements

You can create an automation that reads the shopping list aloud on Sunday evenings before the weekly grocery run:

1. Trigger: Time at 18:00, Sundays.
2. Action: Call service > Notify: "Here is this week's shopping list" followed by the list items.

Home Assistant does not expose the list contents directly in simple automation actions, so a practical beginner approach is to check the list on your phone and ask Ollama to organize it by store section:

> "Organize this shopping list by grocery store section: milk, eggs, bread, chicken, apples, broccoli, toilet paper, detergent."

Copy the organized list to your phone before you shop.

## Routine 4: Appliance rules

Appliance rules prevent accidents and reduce energy bills. Always test appliance automations with a lamp or low-risk device before using them with heaters, cookers, or other high-wattage appliances.

### Smart plug setup

Plug an appliance into a smart plug (for example, a space heater, coffee maker, or dehumidifier). Add the plug to Home Assistant and note its entity name, such as `switch.space_heater`.

### Space heater safety rule

Rule: turn off the heater if no one has been home for thirty minutes, and turn it back on when someone returns if the room is cold.

1. Add an automation named "Space heater off when away."
2. Trigger: Home changes to "not_home" and no person is home for thirty minutes.
3. Action: Call service > Switch: Turn off `switch.space_heater`.
4. Add a second automation named "Space heater on when home."
5. Trigger: Any person arrives home.
6. Condition: Temperature in the living room is below 68°F (use a temperature sensor entity, or skip this condition to always turn the heater on).
7. Action: Call service > Switch: Turn on `switch.space_heater`.

### Coffee maker morning rule

Rule: start the coffee maker at 6:30 am on weekdays only if someone is home.

1. Trigger: Time at 06:30, Monday through Friday.
2. Condition: At least one person is home.
3. Action: Call service > Switch: Turn on `switch.coffee_maker`.
4. Add a second automation to turn it off at 07:30 am so it does not run all day.

### Testing appliance rules safely

Never test a heater rule with the actual heater the first time. Replace `switch.space_heater` with a lamp entity (`switch.test_lamp`), run the rule, and confirm the lamp turns off and on as expected. Once you trust the automation, swap in the heater entity.

## Weekly routine review

Every Sunday, spend ten minutes reviewing your routines:

1. Open the Home Assistant dashboard.
2. Check Settings > Automations & Scenes. Confirm every automation is enabled and its last run time looks right.
3. Check the shopping list and clear bought items.
4. Ask Ollama to suggest improvements:

> "Here are my current home routines: [paste your list]. Suggest one new automation that would save time or improve safety."

5. Update your printable routine planner (see the Getting Started chapter) with any changes.

## Troubleshooting

- **Lights do not turn on:** Confirm the light is added to Home Assistant and controllable from its device page. Check the entity name in your automation.
- **Notification never arrives:** Confirm the Home Assistant app is installed and notifications are enabled on your phone. Test with Settings > Developer Services > Notify.
- **Sunset automation fires at the wrong time:** Confirm your home location is set correctly in Home Assistant > Configuration > General.
- **Heater rule does not trigger:** Confirm presence detection is working. Check the automation trace history under Settings > Automations & Scenes.

These routines are published by Asdale Dynamics, LLC. Adapt them to your home, add new ones as your needs change, and keep your data local.
