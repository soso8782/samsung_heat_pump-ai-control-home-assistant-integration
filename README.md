<p align="center"><img src="images/logo.png" width="120" alt="Logo"></p>

# Samsung Heat Pump AI Control – Home Assistant integration

[![English](https://img.shields.io/badge/lang-English-blue.svg)](README.md) [![Slovenčina](https://img.shields.io/badge/jazyk-Sloven%C4%8Dina-green.svg)](README.sk.md)

[![Donate with PayPal](https://img.shields.io/badge/Donate-PayPal-00457C?logo=paypal&logoColor=white)](https://www.paypal.com/paypalme/sonics007) [![Support on Ko-fi](https://img.shields.io/badge/Ko--fi-Support-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/soso8782)
If this project saves you money or time, you can buy me a coffee via PayPal or Ko-fi. Thank you! ☕

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://hacs.xyz/docs/faq/custom_repositories)
[![Version](https://img.shields.io/github/v/tag/soso8782/samsung_heat_pump-ai-control-home-assistant-integration?label=version&sort=semver)](https://github.com/soso8782/samsung_heat_pump-ai-control-home-assistant-integration/tags)

A custom component for Home Assistant that connects HA to the
**[Samsung Heat Pump AI Control](https://github.com/soso8782/samsung_heat_pump-ai-control)** web app – an AI agent for Samsung EHS heat pumps
(Mono and Split, controlled through ESPHome and the NASA bus). In Home Assistant it creates one device with entities for
monitoring rooms, water, the compressor, DHW and the agent, and lets you change the agent mode and the target room temperature.

The integration is translated into Slovak and English. The app itself (web UI, notifications and the AI agent) is also available
in Slovak and English: the web UI is switched with the SK/EN switch, and the language of the agent and notifications is set with
`UI_LANG` or in the app under Settings → "Language of notifications and the agent".

*Slovak documentation: [README.sk.md](README.sk.md).*

With app 4.2.0 or later, optional NASA readings mapped in the app appear as read-only entities. [Zone mapping guide](https://github.com/soso8782/samsung_heat_pump-ai-control/blob/main/docs/COMPATIBILITY.md#optional-zone-readings).

## Heating profiles in 2.4.0

With [server 4.0.0](https://github.com/soso8782/samsung_heat_pump-ai-control/blob/main/docs/HOME.md) or later, Home Assistant discovers five additional read-only sensors. They show heating system type, total mapped zones, zones with underfloor heating, zones with radiators and the configured night schedule mode. A mixed zone counts once in the total and in both emitter groups. Zero means no matching zones have been mapped. The schedule mode describes configuration, not whether setback is active right now.

Earlier servers keep their existing entities. The optional profile summary contains no HA sensor IDs or room targets. After upgrading, reload the integration and check the device page. No Modbus adapter is required for this integration. It talks to the application's local HTTP API.

## Requirements

- a running **Samsung Heat Pump AI Control app, version 2.3.0 or newer** (the `/api/ha/v1` interface),
- Home Assistant 2024.11 or newer,
- a network connection from Home Assistant to the app (data is read locally, `local_polling`, every 30 s by default).

## Installation

**Via HACS (custom repository):**
1. HACS → menu ⋮ at the top right → **Custom repositories**.
2. Repository: `https://github.com/soso8782/samsung_heat_pump-ai-control-home-assistant-integration`, category **Integration**.
3. Install **Samsung Heat Pump AI Control** and restart Home Assistant.

**Manually:** copy the `custom_components/samsung_heat_pump_ai_control` folder to `config/custom_components/` and restart Home Assistant.

**Upgrading from 1.x (old domain `kurenie_ai`):** version 2.0.0 uses the new domain
`samsung_heat_pump_ai_control`. Delete the old integration entry in Home Assistant, remove the old
`custom_components/kurenie_ai` folder (HACS: Remove), install 2.0.0, restart and add the integration again.
Entity IDs change; update automations and dashboards that use them.

## Setup

1. In the Samsung Heat Pump AI Control app open **Settings → Home Assistant integration** and click **Create key**.
   The key is shown only once (only its SHA-256 fingerprint is stored on the server). A new key replaces the old one, **Revoke key** disconnects the integration.
2. In Home Assistant: **Settings → Devices & services → Add integration → Samsung Heat Pump AI Control**.
3. Enter the app address (e.g. `http://192.168.1.50`) and the key.
4. You can change the refresh interval (15 – 300 s) with **Configure** on the integration.
   When you revoke or replace the key, Home Assistant offers to re-authenticate.

## Samsung Heating sidebar

After installing the integration and restarting Home Assistant, administrators see **Samsung Heating** in the sidebar. The dashboard shows an animated heating circuit that follows compressor and hot water state. Select a room or a measurement to open its chart, then select a period and move the time slider to inspect individual readings. The night schedule, Away mode and heating controls are available on separate tabs.

The expanded history and seven-day view require heating server **4.3.6** or later.

Use **Open full heating app** for installation profiles, detailed analytics, sensors, user administration and other advanced settings.

## Assign sensors without YAML

In Home Assistant, open **Samsung Heating → Devices**. In the Heating web app, open **Sensors**. Load the Home Assistant devices, choose a room and device type, select the device and click **Assign**. The app discovers thermometers, valves or thermostats that expose a heating setpoint, and window or door contacts. Assigning a window enables its existing monitoring rules. Assigning a valve leaves the night schedule setting as configured.

Device assignment requires Heating server **4.3.7** or later. When a thermometer changes the telemetry mapping, use **Apply thermometer changes** to restart the Heating services. A reference room's heat pump control source remains an explicit setting in the home profile.

## Vacation and CarPlay

Open **Samsung Heating → Vacation** to enter days away, local return time, the reference room target, and optional hot water boost settings. Preview the estimated recovery, save the plan and start it. The heating server keeps the plan and attempts to restore the previous room target before your return. The app can pause its scheduled hot water boost while away. The unit retains normal hot water and protective cycles. A pre-return boost needs recent tank readings, enough history for a rate estimate, and the same checks as a manual boost.

On your iPhone, add the **Start Vacation** and **End Vacation** buttons to **Home Assistant → Companion app → CarPlay → Quick access**. The buttons use the saved plan. Edit and preview the plan in the Home Assistant app. Requires Heating server **4.4.0**. [CarPlay controls](https://companion.home-assistant.io/docs/carplay/#what-you-can-control)

## Heating settings menu

Open **Settings → Devices & services → Samsung Heat Pump AI Control → Configure**. The menu groups the night schedule, Away settings, agent mode, reference-room target and integration refresh interval. With server **4.2.2** or later, the night schedule shows the stored mode, radiator targets, weekday and weekend times and room setback. Changes are saved to the heating app. The menu links to the web app for installation profiles and administration.

## Entities

Device "Samsung Heat Pump AI Control" (manufacturer Samsung).

| Type | Entities |
|---|---|
| sensor | outdoor temperature; temperature of each room (attributes `min_target`, `reference`); flow temperature, return temperature, target flow temperature from the heating curve, Delta T; compressor frequency; curve offset; DHW temperature (if there is DHW); error code; agent status (ok / pozor / problém); last agent assessment (full text in the `summary` attribute); alerts (count, list in the `alerts` attribute) |
| binary_sensor | compressor running; defrost; DHW heating (if there is DHW); problem (alert or error code ≠ 0); connection of the ESP, the collector and Home Assistant |
| select | agent mode (off / advise only / control) |
| number | target room temperature (step 0.5 °C, range given by the app) |
| button | run the agent now; start DHW heating (if there is DHW) |

After each action the data is refreshed immediately. If the app rejects an action (e.g. DHW heating cannot be started now), Home Assistant shows its message.

The integration does not provide consumption and COP for the Energy dashboard – the app publishes those via MQTT (`ha_pub.py`).

## Troubleshooting

- **Failed to connect:** check the address (http or https) and that the app is running.
- **Key is invalid:** create a new key in the app and enter it again.
- **Detailed logs:**
  ```yaml
  logger:
    logs:
      custom_components.samsung_heat_pump_ai_control: debug
  ```

## Tests

```bash
python -X utf8 -m unittest discover -s tests -v
```

The tests run without Home Assistant (pure logic, syntax, JSON, translations). The test that checks the paths against the server
runs if the `KURENIE_APP` variable points to the Samsung Heat Pump AI Control app folder.

## Night minimum temperatures (Kúrenie 4.5.0+)

Night setback settings now include separate minimum temperatures for the bedroom and children’s room. Leave blank to use the daytime minimum. The house setback ends early if the same room stays below its minimum for 15 minutes. Radiator targets stay unchanged.

## Radiator valves (Kúrenie 4.6.0+, HA 2.14.0+)

In **Radiator valves** in the heating app or Home Assistant sidebar panel, select **Include in schedule**, enter a night target and save each valve. New valves start outside the schedule. Set the shared times and enable automatic control in Night settings. The schedule lowers targets in heating mode only. It leaves switched-off valves off. Morning restoration and removing a valve from the schedule respect manual changes. Room minima below the cards protect comfort even in rooms without valves.

Use **Live controls** for temperature and mode. **Device settings** shows supported options and readings from Home Assistant. Confirm each immediate command separately. Assign missing valves under Sensors or Devices. A device’s own program may override the shared schedule.

## Night schedule scope (Kúrenie 4.7.0+, HA 2.15.0+)

Choose the automatic night schedule scope in **Radiator valves** or night settings. **Valves only** changes selected radiator targets. **Whole house** adjusts only the house target or heating water offset, depending on heat pump regulation. **Combined** preserves the previous behavior and controls both.

Select Control and enable the automatic night schedule. Switching during the night restores the previous settings for controls leaving the schedule, unless changed manually. With automatic scheduling unchecked, the classic house setback applies. Vacation mode is independent.

## Ventilation

With heating server 4.8.2 or newer, open **Samsung Heating → Devices → Ventilation**. If a closed window still reports open, select **Ignore until closed**. Heating, reminders and ventilation time exclude this contact until it reports closed or you choose **Resume monitoring**. The raw reading remains visible. Both apps use the same setting. The panel checks for updates every 12 seconds while visible and idle.

## Radiators during ventilation

With heating server 4.9.0+ and integration 2.17.0+, open **Devices → room → Radiator during ventilation**. Assign a valve and an enabled contact first. Enable the rule for each room you want to control. In winter automatic control, an open contact lowers the heating target to 5 °C after 5 seconds by default. The timer starts when the controller sees the opening. Use direct MQTT for fast reporting. HA polling, network and valve response can add delay.

Closing the last window restores the applicable day or night target with no default delay. Both delays are adjustable from 0 to 600 seconds. Ignoring the last open contact bypasses the closing delay. Manual target changes take priority. A 5 °C target does not verify physical valve closure. Disable the valve’s own window detection if you want to use only contact sensors.
