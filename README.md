# Mahmoud A. — Portfolio

Creative Developer portfolio. *I don't wait for doors. I build them.*

Live: https://mahmoud-builds.vercel.app
(mirror: https://mahmoudamr-xi.vercel.app)

Single-file static site (`index.html`, assets embedded) — liquid-chrome intro,
eyes that follow the cursor, metallic robot reveal, light/dark and
Arabic/English toggles.

Projects: OFinder · TSMOM Trading System · T2 Remote · DS (@dshype)

## Develop

Edit `template.html`, then rebuild the deployable single file:

```sh
python3 build.py   # writes index.html from template.html + assets/
```

Assets live in `assets/` as base64 text (`*.webp.b64`) so the repository
stays plain UTF-8; `build.py` embeds them into `index.html`.
Pushing to `main` auto-deploys via Vercel.
