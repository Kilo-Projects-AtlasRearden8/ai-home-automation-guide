# Getting Started with AI Home Automation

Welcome to the beginner manual for automating your home routines with AI, brought to you by Asdale Dynamics, LLC. This guide is written for people who are not software engineers. If you can install an app on your phone and plug a device into a wall outlet, you can follow these steps. Everything here uses free tools, keeps your data inside your home, and never requires a cloud camera.

## What this manual covers

This manual walks you through setting up a privacy-first home automation hub that can:

- Turn lights on and off on a schedule or by voice
- Speak reminders through your smart speakers
- Maintain a shared shopping list anyone in the household can add to
- Run appliance rules, such as turning off a space heater when no one is home
- Do all of this locally, without sending video or audio to the cloud

By the end of this guide you will have a working home automation server, a handful of tested routines, and a printable planner you can fill out with your family.

## Who this is for

This guide is written for:

- Homeowners and renters who want smarter homes without monthly subscription fees
- Caregivers who need reliable reminders for medication, meals, or appliance checks
- Beginners who have heard about AI and home automation but do not know where to start
- Anyone who prefers their home data to stay inside their own walls

No coding experience is required. You will copy and paste commands, click buttons in a web browser, and fill in a printable planner.

## What you need

You only need three things to get started:

1. A spare computer or a Raspberry Pi (Raspberry Pi 4 or newer recommended, 4 GB RAM or more)
2. An Ethernet cable and access to your home Wi-Fi router
3. About two hours of uninterrupted time

Optional but useful:

- Smart lights, smart plugs, or a smart speaker that work with Home Assistant
- A printer for the routine planner (you can also fill it out digitally)

If you do not own any smart devices yet, you can still follow the entire guide. The automations will run in simulation mode until you add hardware.

## Step 1: Pick your automation hub

The heart of this setup is Home Assistant, a free open-source home automation platform. It runs locally on your hardware, so your routines keep working even if your internet goes down. Home Assistant integrates with more than two thousand devices and services, which means your lights, plugs, and speakers can all live in one app instead of ten.

Choose one of the following:

- **Raspberry Pi 4 or 5** with a 32 GB or larger microSD card. This is the most popular option because it is small, cheap, and uses little power.
- **An old laptop or desktop** you already own. Any x86 computer from the last ten years works fine.
- **A virtual machine** on a server you already run, if you are comfortable with that.

## Step 2: Install Home Assistant OS

1. Download the Home Assistant Operating System image for your hardware from the official Home Assistant website.
2. Download the free BalenaEtcher tool to flash the image to your microSD card or USB drive.
3. Flash the image, then insert the card into your Raspberry Pi or boot your computer from the USB drive.
4. Connect the device to your router with an Ethernet cable for the most reliable setup. Wi-Fi works too, but Ethernet is recommended for the first installation.
5. Power on the device. It will take a few minutes to boot.

On your phone or laptop connected to the same Wi-Fi network, open a web browser and go to:

```
http://homeassistant.local:8123
```

If that address does not load, find the IP address of your Home Assistant device from your router's admin page and use:

```
http://<device-ip-address>:8123
```

You will see the Home Assistant setup wizard. Create your first user account. This account owns your home automation system, so choose a password you will remember.

## Step 3: Complete the setup wizard

Home Assistant will automatically scan your network for smart devices. If it finds lights, plugs, or speakers, it will offer to add them. You can add them now or skip and add them later; both work.

Give your home a name, set your location (so sunrise and sunset automations work correctly), and choose your units and currency. Finish the wizard. You are now looking at the Home Assistant dashboard.

## Step 4: Install the Ollama add-on for local AI

This manual uses Ollama to run a language model entirely inside your home. Nothing leaves your network.

1. In Home Assistant, go to Settings > Add-ons > Add-on Store.
2. Search for "Ollama" and install the official Ollama add-on.
3. Start the add-on and enable "Show in sidebar" so you can open it easily.
4. Open Ollama from the sidebar. You will see a simple interface for managing models.

Pull a small model that runs well on modest hardware:

```
ollama pull phi3
```

If your hardware is stronger (8 GB RAM or more), you can also try:

```
ollama pull llama3.1
```

You only need one model for this guide. Phi-3 is fast and works well for routine planning, reminder text, and simple rules.

## Step 5: Create your first automation

Let us build a simple bedtime routine: at 10:00 pm on weeknights, dim the living room lights and announce a reminder to lock the front door.

1. In Home Assistant, go to Settings > Automations & Scenes > Add Automation.
2. Choose "Create a new automation" and start with an empty automation.
3. Set the trigger to "Time" at 22:00, Monday through Friday.
4. Add an action to call the light service: turn on the living room light with brightness at 30 percent.
5. Add a second action to send a notification to your phone: "Bedtime reminder: please lock the front door."
6. Save the automation and toggle it on.

At 10:00 pm on the next weekday, your lights will dim and your phone will buzz. That is your first working AI home routine.

## Step 6: Build a shopping list helper

Home Assistant has a built-in shopping list. Anyone with the Home Assistant app on their phone can add items, and anyone can check them off.

1. Go to Settings > Devices & Services > Helpers > Create Helper.
2. Choose "Shopping List" and name it "Family Groceries."
3. Open the Home Assistant app on your phone, go to the shopping list, and add milk, eggs, and bread.
4. On your dashboard, add the shopping list card so everyone can see it at a glance.

You can also automate reminders tied to the list. For example, when an item is checked off, Home Assistant can log the purchase in a note for your records.

## Step 7: Add appliance rules

Appliance rules keep your home safe and save energy. Here is a common example: turn off a space heater plugged into a smart plug when no one has been home for thirty minutes.

1. Plug the space heater into a smart plug and add the plug to Home Assistant.
2. Create an automation with a trigger based on the "Home" mode changing to "Away."
3. Add a wait action of thirty minutes.
4. Add an action to turn off the smart plug.
5. Add a second trigger: when someone comes home, turn the plug back on if the temperature is below 68 degrees Fahrenheit.

Test this rule with a lamp instead of a heater the first time, so you can verify it works without safety risk.

## Step 8: Use AI to plan your routines

Open Ollama in the Home Assistant sidebar. Ask it to help you write a weekly routine:

> "I am a nurse who works three twelve-hour shifts per week. I need a bedtime routine, a morning reminder to pack my lunch, and a weekly shopping list. Keep it simple and printable."

Copy the output into the printable planner in the next section. You can ask Ollama to revise the plan until it fits your schedule. Because Ollama runs locally, your schedule details never leave your house.

## Printable routine planner

Fill this out with your household and post it on the refrigerator:

| Time | Days | Routine | Device or Action | Done? |
|------|------|---------|------------------|-------|
| 7:00 am | Mon-Fri | Wake up | Kitchen lights on | [ ] |
| 8:00 am | Weekdays | Leave for work | Thermostat to 65°F | [ ] |
| 6:00 pm | Mon-Fri | Return home | Porch light on | [ ] |
| 8:30 pm | Weeknights | Bedtime prep | Living room lights dim | [ ] |
| 10:00 pm | Weeknights | Sleep | All lights off, door locked | [ ] |

Print this page and keep a pencil nearby. Review it every Sunday and adjust as your schedule changes.

## Troubleshooting

- **Home Assistant will not load:** Make sure your computer and phone are on the same Wi-Fi network. Try the IP address instead of homeassistant.local.
- **Devices are not discovered:** Restart Home Assistant and try again. Some devices need to be put in pairing mode first.
- **Ollama will not start:** Make sure your Raspberry Pi has at least 4 GB of RAM. Try the phi3 model, which is the lightest.
- **Automation does not run:** Check Settings > Automations & Scenes to confirm the automation is toggled on. Look at the automation's trace history to see what went wrong.

## Next steps

Once you are comfortable with these basics, explore:

- Voice assistants you can self-host, such as Home Assistant's Assist pipeline
- Presence detection using your phone's location
- Custom dashboards for each family member
- Adding more smart devices as your budget allows

This manual is published by Asdale Dynamics, LLC, a beginner-friendly AI education and tools company. All tools in this guide are free and open source. Keep this guide handy and build your routines one step at a time.
