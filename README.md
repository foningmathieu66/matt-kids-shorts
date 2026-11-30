# Matt's kids Shorts

Daily vertical YouTube Shorts for young children starring Matt and his friend Bunny.

- `render/` – shared drawing, narration (Kokoro) and rendering scripts
- `episodes/<NN-name>/` – one folder per episode: `episode.py` (script + scenes) and `meta.json` (YouTube title, description, tags)
- Pushing an episode folder runs `.github/workflows/render.yml`, which renders the video and attaches the MP4 to a release tagged `ep-<NN-name>`.
