# Contributing

Thanks for helping improve Chowa Projector!

## Issues
- Search existing issues first.
- Include Home Assistant version, projector model/firmware, chowa-remote version, and the integration
  diagnostics (Settings → Devices & services → Chowa Projector → ⋮ → Download diagnostics) if available.
- For behaviour problems, mention whether the app's own web page (`http://<projector-ip>:8765`) works.

## Pull requests
- Open an issue first for larger changes.
- Keep one logical change per PR.
- Python code must stay dependency-free (standard library + Home Assistant helpers only).
- Update `README.md`, `README.es.md` and `CHANGELOG.md` when the behaviour or the API changes.
- Do not include the chowa-remote APK or any of its code: the app repo has no license. The integration
  must only talk to its HTTP API.
