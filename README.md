# Chowa Projector (Home Assistant)

Integración para Home Assistant que controla proyectores Chowa que corren la app
[chowa-remote](https://github.com/aguara-guazu/-chowa-p8-virtual-remote) (servidor HTTP en el
puerto 8765). Probada en un **Chowa B2** (Android 9, mt5862_bga_1g) con chowa-remote v1.0.0.

No incluye ni redistribuye la app: hay que instalarla en el proyector (ver "Requisitos").
Esta integración sólo habla con su API HTTP local.

## Requisitos

- Proyector con la app **chowa-remote** instalada y corriendo (puerto 8765 accesible desde HA).
  El repo de la app: <https://github.com/aguara-guazu/-chowa-p8-virtual-remote>
  (el APK se instala por pendrive; el setup usa Activity Launcher para activar la depuración
  y deja adbd en TCP 5555 vía `/system/etc/init/adbwifi.rc`).
- Home Assistant 2026.6 o superior.

## Instalación

### HACS (repositorio personalizado)
1. HACS → Integraciones → ⋮ → *Repositorios personalizados*.
2. Agregá la URL de este repo como *Integration*.
3. Buscá "Chowa Projector", instalá y reiniciá HA.

### Manual
Copiá `custom_components/chowa/` a `/config/custom_components/chowa/` y reiniciá HA.

## Configuración

Ajustes → Dispositivos y servicios → *Agregar integración* → **Chowa Projector**.

| Campo | Default | Descripción |
|---|---|---|
| IP del proyector | `10.0.30.25` | IP del proyector en la LAN |
| Puerto | `8765` | Puerto del control web de chowa-remote |

La configuración valida la conexión contra `GET /api/status` antes de guardar. Se puede
eliminar/re-agregar desde la UI; no hay YAML.

## Entidades

| Entidad | Descripción |
|---|---|
| `remote.proyector_chowa_control_remoto` | `remote.send_command` con las teclas del proyector |
| `binary_sensor.proyector_chowa_encendido` | `on` si la app responde (proyector encendido) |
| `sensor.proyector_chowa_app` | App/ventana actual (atributos `window`, `volume`) |
| `sensor.proyector_chowa_volumen` | Volumen actual (%) |
| `media_player.proyector_chowa_audio` | Volumen ajustable (`volume_set`, `volume_mute`) y estado |

### Teclas de `remote.send_command`

`power`, `up`, `down`, `left`, `right`, `ok`, `back`, `home`, `menu`, `settings`, `input`,
`vol_up`, `vol_down`, `mute`, `play_pause`, `rewind`, `forward`, `prev`, `next`,
`focus_up`, `focus_down`

Ejemplo de tarjeta `universal-remote-card` (platform `Generic Remote`, `remote_id:
remote.proyector_chowa_control_remoto`) — los botones usan `action: key` con esos nombres.

## Servicios

- `chowa.send_text` — escribe texto en el campo enfocado (`text`)
- `chowa.send_key` — envía una tecla por nombre (`key`)
- `chowa.open_screen` — abre una pantalla de ajustes del proyector (`screen`: `settings`,
  `keystone`, `keystone4`, `wifi`, `bluetooth`, `sound`, `apps`, `language`, `datetime`,
  `keyboard`, `about`, `developer`)
- `chowa.launch_app` — abre una app por su component (`component`, como lo devuelve
  `GET /api/apps`)

## Créditos y licencia

- La app **chowa-remote** es de [aguara-guazu](https://github.com/aguara-guazu/-chowa-p8-virtual-remote);
  este repo no la incluye. Ojo: el repo de la app no declara licencia, así que se usa tal cual
  desde su release, sin redistribuirla.
- Esta integración es código propio y se publica bajo licencia MIT (ver `LICENSE`).
