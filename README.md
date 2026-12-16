<p align="center">
  <img src="logo.png" alt="Model Viewer logo" width="160">
</p>

# Model Viewer

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-ffdd00?style=flat&logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/retroventures_hayden)

📸 Instagram: [@triple_dino07](https://www.instagram.com/p/DhBb_LlCfa2/)

**Self-hosted 3D model viewer for ZimaOS** — upload GLB, GLTF, STL and OBJ models to your own server, orbit them in the browser, explode assemblies into their parts, and inspect every component by name.

Built for browsing the [Wrist Radar](https://github.com/RetroVentures-Hayden) build's parts, but it works with any model you throw at it. Models live in the companion (private) repo: **3d-models**.

## Features

- **Upload from the browser** — button or drag & drop; models are stored on the server and stay in the list
- **Exploded view** — a slider (or the Assembled / Exploded buttons) floats an assembly's parts apart and back together
- **Parts list** — every named part in a model, tap to highlight it, untick to hide it
- **Orbit controls** — drag to rotate, scroll/pinch to zoom, optional auto-rotate
- **No build step, no database** — one small Python file (standard library only) serves everything

## Run it

With Docker Compose:

```sh
docker compose up -d
```

Then open `http://<your-server>:8093`. On ZimaOS the included `x-casaos` metadata makes it appear as a dashboard app named **Model Viewer**.

Uploaded models are saved to the `models/` folder next to `server.py`.

## Notes

- This repo loads [three.js](https://threejs.org/) from the unpkg CDN. For a fully offline install, download the three.js module build and addons into a `lib/` folder and point the import map in `index.html` at them (the ZimaOS deployment does exactly that).
- Exploded view separates a model's meshes, so it works best with multi-part GLB/GLTF files whose parts are separate, named meshes. Single-mesh STL/OBJ files still load and orbit fine.

## License

MIT
