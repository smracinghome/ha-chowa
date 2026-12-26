# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.2] - 2026-12-26

### Fixed
- Manifest key order (hassfest) and repository topics for the Marketplace validation.

## [0.2.1] - 2026-12-26

### Changed
- English README, Spanish translation (`README.es.md`), `CONTRIBUTING.md` and a validation workflow.
- Config-flow strings moved to English with a Spanish translation.

### Fixed
- Manifest metadata (`codeowners`, `dependencies`, `after_dependencies`).

## [0.2.0] - 2026-12-26

### Added
- Config flow (IP + port, validated against `/api/status`).
- `remote` entity (`remote.send_command`) with key injection, including `focus_up` / `focus_down`.
- `binary_sensor` (power), `sensor` (current app and volume) and `media_player` (volume control).
- Services `chowa.send_text`, `chowa.send_key`, `chowa.open_screen`, `chowa.launch_app`.
- Local brand images (`brand/icon.png`, `logo.png`, dark variants).
- Spanish and English documentation.

## [0.1.0] - 2026-12-26

### Added
- Initial integration: coordinator polling `/api/status`, `sensor`, `binary_sensor` and `remote`.
