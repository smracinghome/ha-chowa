# Chowa Projector (Home Assistant)

[![Open your Home Assistant instance and open a repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=smracinghome&repository=ha-chowa&category=integration)



Integración para Home Assistant que controla proyectores **Chowa** con Android que corren la app
[chowa-remote](https://github.com/aguara-guazu/-chowa-p8-virtual-remote): un servidor HTTP local
(puerto 8765) que inyecta las teclas del control en el receptor IR del propio proyector.
Probada en un **Chowa B2** (Android 9, `mt5862_bga_1g`, firmware userdebug) con chowa-remote v1.0.0.

**Esta integración no incluye ni redistribuye la app**; sólo habla con su API HTTP local.

## Qué te da

- Control remoto por Wi‑Fi (sin línea de vista, como sí pasa con el IR): flechas, OK, atrás, home,
  menú, input, volumen, mute, foco motorizado y teclas multimedia.
- Estado *encendido/apagado* (la app sólo responde con el proyector despierto).
- Qué app o pantalla está abierta, y el volumen actual.
- Volumen ajustable desde un `media_player`.
- Servicios para escribir texto, abrir apps y abrir pantallas de ajustes del proyector.

## Cómo funciona

```
HA  ──HTTP──►  10.0.30.25:8765  (app chowa-remote, en el proyector)
                       │
                       └─ adb shell al adbd local (127.0.0.1:5555) ──►  input events EV_KEY
```

- La integración hace `GET /api/status` cada 20 s (coordinador) y `POST /api/key` etc. cuando usás
  las entidades o servicios.
- `binary_sensor` y `media_player` se consideran encendidos si `/api/status` responde con
  `state == "device"`; si el proyector se apaga, el coordinador da error y las entidades pasan a
  `unavailable`.
- Las teclas `focus_up` / `focus_down` usan `/api/focus` (foco motorizado del fabricante); el resto
  usa `/api/key`.

## Requisitos

1. Proyector Chowa con Android.
2. Instalar la app **chowa-remote** en el proyector (ver el repo de la app para el paso a paso):
   - Descargar el APK del [release](https://github.com/aguara-guazu/-chowa-p8-virtual-remote/releases/latest)
     y pasarlo a un pendrive.
   - Instalar *ES File Explorer* desde la App Store del proyector y con él instalar
     *Activity Launcher* (de F-Droid) y el APK.
   - Con Activity Launcher: `Settings → About` (tocar "Compilación" 7 veces) y después
     `Developer options → USB debugging`.
   - Desde una PC con `adb`: `adb connect <IP>:5555`, `adb root`, y seguir `scripts/setup-projector.sh`
     del repo de la app (copia `adbwifi.rc` a `/system/etc/init/`, instala la app y apaga el modo USB
     para que el arranque no rompa el Wi‑Fi en el modelo P8; en el B2 el Wi‑Fi aguanta igual).
   - Reiniciar el proyector. La app queda en `http://<IP>:8765`.
3. Home Assistant 2026.6 o superior.

> Nota: el repo de la app **no declara licencia**, así que se usa tal cual desde su release. No la
> copiamos ni la incluimos acá.

## Instalación de la integración

### HACS (repositorio personalizado)

1. HACS → Integraciones → ⋮ → *Repositorios personalizados*.
2. Agregá la URL de este repo, categoría *Integration*.
3. Buscá **Chowa Projector**, instalá y reiniciá Home Assistant.

### Manual

Copiá `custom_components/chowa/` a `/config/custom_components/chowa/` y reiniciá HA.

## Configuración

Ajustes → Dispositivos y servicios → *Agregar integración* → **Chowa Projector**.

| Campo | Default | Descripción |
|---|---|---|
| IP del proyector | `10.0.30.25` | IP del proyector en la LAN |
| Puerto | `8765` | Puerto del servidor de chowa-remote |

Valida la conexión con `GET /api/status` antes de guardar (si no responde, muestra "No se puede
conectar"). Todo se maneja desde la UI; no hay YAML. El nombre del dispositivo es *Proyector Chowa*,
así que los `entity_id` dependen de cómo lo haya renombrado HA (los de abajo son los que toma por
defecto).

## Entidades

| Entidad | Tipo | Descripción |
|---|---|---|
| `remote.proyector_chowa_control_remoto` | remote | Teclas del proyector vía `remote.send_command` |
| `binary_sensor.proyector_chowa_encendido` | binary_sensor (power) | `on` si la app responde |
| `sensor.proyector_chowa_app` | sensor | App o pantalla actual (atributos `window`, `volume`) |
| `sensor.proyector_chowa_volumen` | sensor (%) | Volumen actual |
| `media_player.proyector_chowa_audio` | media_player | Estado + volumen (`volume_set`, `volume_mute`) |

### Teclas de `remote.send_command`

`power`, `up`, `down`, `left`, `right`, `ok`, `back`, `home`, `menu`, `settings`, `input`,
`vol_up`, `vol_down`, `mute`, `play_pause`, `rewind`, `forward`, `prev`, `next`, `focus_up`,
`focus_down`

Ejemplo:

```yaml
action: remote.send_command
target:
  entity_id: remote.proyector_chowa_control_remoto
data:
  command: [ok]
```

### Tarjeta de ejemplo (universal-remote-card)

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

## Servicios

| Servicio | Campos | Qué hace |
|---|---|---|
| `chowa.send_text` | `text` | Escribe texto en el campo enfocado (búsqueda, formularios) |
| `chowa.send_key` | `key` | Envía una tecla por nombre (las mismas de arriba) |
| `chowa.open_screen` | `screen` | Abre una pantalla de ajustes: `settings`, `keystone`, `keystone4`, `wifi`, `bluetooth`, `sound`, `apps`, `language`, `datetime`, `keyboard`, `about`, `developer` |
| `chowa.launch_app` | `component` | Abre una app por su component (`paquete/.Actividad`, como devuelve `GET /api/apps`) |

## Notas

- Si el proyector se apaga, las entidades quedan `unavailable` (no hay forma de leer el estado
  mientras está dormido); al volver, el coordinador reintenta en el próximo ciclo.
- El sensor de app puede quedar `unknown` si `dumpsys window` del sistema no devuelve una ventana
  con foco (por ejemplo tras un ANR del launcher); no es un fallo de la integración.
- Las rutas son las de la app chowa-remote v1.0.0 (`/api/status`, `/api/key`, `/api/focus`,
  `/api/volume`, `/api/text`, `/api/open`, `/api/launch`, `/api/apps`).

## Créditos y licencia

- **chowa-remote** es de [aguara-guazu](https://github.com/aguara-guazu/-chowa-p8-virtual-remote).
  Este repo no la incluye; el repo de la app no declara licencia, así que se usa desde su release.
- Esta integración es código propio, bajo licencia MIT (ver `LICENSE`).
