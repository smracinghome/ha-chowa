# Chowa Projector (Home Assistant)

[![Open your Home Assistant instance and open a repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=smracinghome&repository=ha-chowa&category=integration)



[Español](README.es.md) · English

Home Assistant integration to control **Chowa** Android projectors running the
[chowa-remote](https://github.com/aguara-guazu/-chowa-p8-virtual-remote) app: a local HTTP server (port
8765) that injects the remote's keys into the projector's own IR receiver. Tested on a **Chowa B2**
(Android 9, `mt5862_bga_1g`, userdebug firmware) with chowa-remote v1.0.0.

**This integration does not include or redistribute the app**; it only talks to its local HTTP API.

## What you get

- Wi-Fi remote control (no line of sight, unlike IR): arrows, OK, back, home, menu, input, volume, mute,
  motorized focus and media keys.
- On/off state (the app only answers while the projector is awake).
- Current app / window and volume.
- Adjustable volume through a `media_player`.
- Services to send text, launch apps and open projector settings screens.

## How it works

```
HA  ──HTTP──►  10.0.30.25:8765  (chowa-remote app, on the projector)
                       │
                       └─ adb shell to the local adbd (127.0.0.1:5555) ──►  input events EV_KEY
```

- The integration polls `GET /api/status` every 20 s (coordinator) and `POST /api/key` etc. when you use
  the entities or services.
- `binary_sensor` and `media_player` are on when `/api/status` answers with `state == "device"`; if the
  projector powers off the coordinator fails and entities become `unavailable`.
- `focus_up` / `focus_down` use `/api/focus` (vendor motorized focus); everything else uses `/api/key`.

## Requirements

1. Chowa Android projector.
2. Install the **chowa-remote** app on the projector (see the app repo for the walkthrough):
   - Download the APK from the [release](https://github.com/aguara-guazu/-chowa-p8-virtual-remote/releases/latest)
     and copy it to a USB stick.
   - Install *ES File Explorer* from the projector's App Store and use it to install *Activity Launcher*
     (from F-Droid) and the APK.
   - With Activity Launcher: `Settings → About` (tap "Build" 7 times), then
     `Developer options → USB debugging`.
   - From a PC with `adb`: `adb connect <IP>:5555`, `adb root`, then run `scripts/setup-projector.sh`
     from the app repo (it copies `adbwifi.rc` to `/system/etc/init/`, installs the app and turns off USB
     mode so boot does not break Wi-Fi on the P8; the B2 keeps Wi-Fi anyway).
   - Reboot the projector. The app is at `http://<IP>:8765`.
3. Home Assistant 2026.6 or newer.

> Note: the app repo **declares no license**, so it is used as-is from its release. We do not copy or
> bundle it here.

## Installing the integration

### Marketplace (built-in HACS) / HACS
1. Settings → Devices & services → **Marketplace** (or HACS) → ⋮ → *Custom repositories*.
2. Add this repo URL, category *Integration*.
3. Search **Chowa Projector**, install and restart Home Assistant.

### Manual
Copy `custom_components/chowa/` to `/config/custom_components/chowa/` and restart HA.

## Configuration

Settings → Devices & services → *Add integration* → **Chowa Projector**.

| Field | Default | Description |
|---|---|---|
| Projector IP | `10.0.30.25` | Projector IP on the LAN |
| Port | `8765` | chowa-remote web server port |

It validates the connection against `GET /api/status` before saving (shows "Cannot connect" otherwise).
Everything is UI managed; no YAML. Device name is *Proyector Chowa*, so entity IDs depend on how HA
names it (the ones below are the defaults).

## Entities

| Entity | Type | Description |
|---|---|---|
| `remote.proyector_chowa_control_remoto` | remote | Projector keys via `remote.send_command` |
| `binary_sensor.proyector_chowa_encendido` | binary_sensor (power) | `on` when the app answers |
| `sensor.proyector_chowa_app` | sensor | Current app or screen (attributes `window`, `volume`) |
| `sensor.proyector_chowa_volumen` | sensor (%) | Current volume |
| `media_player.proyector_chowa_audio` | media_player | State + volume (`volume_set`, `volume_mute`) |

### `remote.send_command` keys

`power`, `up`, `down`, `left`, `right`, `ok`, `back`, `home`, `menu`, `settings`, `input`,
`vol_up`, `vol_down`, `mute`, `play_pause`, `rewind`, `forward`, `prev`, `next`, `focus_up`,
`focus_down`

Example:

```yaml
action: remote.send_command
target:
  entity_id: remote.proyector_chowa_control_remoto
data:
  command: [ok]
```

### Example card (universal-remote-card)

```yaml
type: custom:universal-remote-card
platform: Generic Remote
remote_id: remote.proyector_chowa_control_remoto
rows:
  - - power
    - home
    - input
    - back
  - - up
    - ok
    - down
  - - vol_up
    - mute
    - vol_down
  - - focus_up
    - focus_down
custom_actions:
  - type: button
    name: up
    tap_action: {action: key, key: up}
    hold_action: {action: repeat}
  - type: button
    name: down
    tap_action: {action: key, key: down}
    hold_action: {action: repeat}
  - type: button
    name: ok
    tap_action: {action: key, key: ok}
  - type: button
    name: back
    tap_action: {action: key, key: back}
  - type: button
    name: home
    tap_action: {action: key, key: home}
  - type: button
    name: input
    tap_action: {action: key, key: input}
  - type: button
    name: power
    tap_action: {action: key, key: power}
  - type: button
    name: vol_up
    tap_action: {action: key, key: vol_up}
    hold_action: {action: repeat}
  - type: button
    name: vol_down
    tap_action: {action: key, key: vol_down}
    hold_action: {action: repeat}
  - type: button
    name: mute
    tap_action: {action: key, key: mute}
  - type: button
    name: focus_up
    tap_action: {action: key, key: focus_up}
  - type: button
    name: focus_down
    tap_action: {action: key, key: focus_down}
```

## Services

| Service | Fields | What it does |
|---|---|---|
| `chowa.send_text` | `text` | Types text in the focused field (search, forms) |
| `chowa.send_key` | `key` | Sends a key by name (same list as above) |
| `chowa.open_screen` | `screen` | Opens a settings screen: `settings`, `keystone`, `keystone4`, `wifi`, `bluetooth`, `sound`, `apps`, `language`, `datetime`, `keyboard`, `about`, `developer` |
| `chowa.launch_app` | `component` | Launches an app by component (`package/.Activity`, as returned by `GET /api/apps`) |

## Notes

- When the projector is off the entities become `unavailable` (there is no way to read the state while
  it sleeps); the coordinator retries on the next cycle once it is back.
- The app sensor can stay `unknown` if the system's `dumpsys window` does not return a focused window
  (for example after a launcher ANR). It is not an integration failure.
- Endpoints match chowa-remote v1.0.0 (`/api/status`, `/api/key`, `/api/focus`, `/api/volume`,
  `/api/text`, `/api/open`, `/api/launch`, `/api/apps`).

## Credits and license

- **chowa-remote** is by [aguara-guazu](https://github.com/aguara-guazu/-chowa-p8-virtual-remote).
  This repo does not include it; the app repo declares no license, so it is used from its release.
- This integration is original code under the MIT license (see `LICENSE`).
