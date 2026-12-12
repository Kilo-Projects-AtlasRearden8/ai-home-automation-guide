# Privacy-First Home Automation

This chapter explains how to keep your home automation completely local, why cloud cameras are a risk, and how to run AI without sending your data to any company. Privacy is a core design principle of this manual, published by Asdale Dynamics, LLC.

## Why local-first matters

Most commercial smart home products work like this: your phone talks to the company's servers, the company's servers talk to your device, and video or voice recordings may be stored on the company's cloud. That means:

- If the company's server goes down, your lights and locks may stop working
- If the company changes its terms or raises prices, your devices may lose features
- Your routines, camera footage, and voice commands are stored somewhere outside your home
- A data breach at the company can expose when you are home or away

A local-first system reverses this. Your Home Assistant hub runs inside your house on hardware you control. Automations run on your network. Your voice commands, if you use them, are processed by a local AI model. Nothing about your home is uploaded by default.

## No cloud cameras

This guide deliberately does not include cloud cameras. Cameras that stream video to a manufacturer's server are the single biggest privacy hole in a smart home. If you want cameras, choose models that support local storage (an SD card in the camera or a network video recorder on your network) and integrate with Home Assistant through the local ONVIF or RTSP integration. Never create an account with a camera vendor that requires cloud upload just to view your own driveway.

For this manual, we assume no cameras at all. Sensors you can use instead:

- Door and window contact sensors (local Zigbee or Z-Wave)
- Motion sensors that trigger lights but do not record video
- Temperature and humidity sensors
- Smart plugs that report energy use

None of these record images or sound.

## Running AI locally with Ollama

This manual uses Ollama to run language models inside your home. Ollama downloads a model file once, stores it on your Home Assistant device, and answers questions using your hardware. No prompt, no reminder text, and no shopping list is sent to an external AI provider.

To confirm your setup is local:

1. Open Ollama in the Home Assistant sidebar.
2. Pull a model: `ollama pull phi3`
3. Turn off your home internet (unplug the WAN cable from your router).
4. Ask Ollama a question through Home Assistant. It should still answer.

If it works without internet, your AI is fully local.

## Data that stays in your home

The following data never leaves your network in this setup:

- Automation schedules and triggers
- Shopping list contents
- Notification and reminder text
- Sensor readings (temperature, motion, door state)
- AI prompts and responses from Ollama
- Your Home Assistant user accounts and passwords

Home Assistant does store backups. Keep those backups on a USB drive plugged into your Home Assistant device, not on a public cloud service.

## Backups

1. In Home Assistant, go to Settings > System > Backups.
2. Create a full backup and download it to a USB flash drive.
3. Repeat once a month or after you add new automations.

If your hardware ever fails, you can reinstall Home Assistant and restore the backup from the USB drive. No cloud account required.

## Network security

Your home automation hub is only as safe as your home Wi-Fi.

- Use a strong, unique password for your Wi-Fi network
- Set up a guest network for visitors so they cannot reach your Home Assistant device
- Change the default password on your router
- Keep Home Assistant updated: go to Settings > System > Updates and install updates when available
- Use strong, unique passwords for each family member's Home Assistant account

## What this guide does not do

- It does not require you to create accounts with AI companies
- It does not upload video or audio anywhere
- It does not sell or share your data
- It is not a medical device and does not replace professional care

If you need help choosing privacy-respecting hardware, look for devices that advertise "local control" or "Works with Home Assistant" without requiring a vendor cloud account.

This privacy guide is published by Asdale Dynamics, LLC, an Indiana company focused on beginner-friendly AI education and practical, local-first tools.
