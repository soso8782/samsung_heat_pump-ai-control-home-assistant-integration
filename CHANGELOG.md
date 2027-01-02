# Changelog

## 2.17.0

- Configure per-room radiator setbacks from contact sensors, with independent opening and closing delays. Requires heating server 4.9.0+.

## 2.16.0

- Devices → Ventilation now shows open and ignored contacts. Ignore a stuck reading until the next closed report or resume monitoring manually. Both apps share the setting. Requires heating server 4.8.2+ for this feature.

## 2.15.0

- Choose Valves only, Whole house or Combined in the night schedule, integration options and Radiator valves tab. Requires heating server 4.7.0+ for the selector.

## 2.14.0

- Added the Radiator valves tab with per-valve night schedules, room minima and device controls. Requires heating server 4.6.0+ for this tab.

## 2.13.0

- Edit bedroom and children’s room night minima in the sidebar and integration options with heating server 4.5.0 or later.

## 2.12.0

- Add a Vacation page with duration, return time, room target and optional hot water boost controls. Home Assistant buttons can start or end the saved plan from CarPlay. Requires heating server 4.4.0.

## 2.11.0

- Choose the preferred thermometer directly on a room card. This option requires heating server 4.3.12.

## 2.10.0

- Show a card for every room and edit its thermometers, valves and window contacts inline. Replacing devices requires heating server 4.3.9.

## 2.9.1

- Automatically refresh assignments saved in the Heating web app. Uses heating server 4.3.8.

## 2.9.0

- Add a Devices tab to assign Home Assistant thermometers, radiator valves and window contacts to rooms.
- Requires heating server 4.3.7 or later for device assignment.

## 2.8.1

- Draw a two-fan Samsung outdoor unit in the heating circuit. Both fans animate when the compressor is running.

## 2.8.0

- Redesign the Samsung Heating sidebar with an animated circuit, interactive measurement charts, room cards and connected-device diagnostics.
- Show 24-hour and seven-day history with a time cursor on heating server 4.3.6 or newer.
- Keep night schedule, Away mode, agent and hot water controls in the sidebar.

## 2.7.2

- Show measured room temperature, reported radiator target, available valve opening and pending daytime restore in the sidebar.

## 2.7.1

- Fix the sidebar WebSocket handlers so Home Assistant can load data and execute commands for administrators.

## 2.7.0

- Add an admin sidebar panel with room readings, a water temperature chart, night schedule and controls.

## 2.6.0

- Add a Configure menu for the night schedule, Away mode, agent mode, room target and polling interval. The schedule forms require heating server 4.2.2 or newer.

## 2.5.0

Adds optional read-only NASA zone measurements from server 4.2.0. Configured zone temperature readings appear in °C. Unavailable readings retain diagnostics such as age and status. Older servers continue to expose their existing entities.

Pridáva voliteľné merania zón NASA zo servera 4.2.0. Dostupnosť údajov závisí od meraní sprístupnených existujúcim mostom.

## 2.4.0

- Discover heating type, mapped zone counts and night schedule mode from the optional home summary in server 4.0.0.
- Retain the existing entity set on older servers and preserve the original integration domain, keys and actions.
- Provide English and Slovak names and translated enum states for the new sensors.

[Setup and compatibility](README.md) · [Slovenský návod](README.sk.md)
