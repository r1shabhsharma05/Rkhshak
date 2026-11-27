# Higgsfield Studio — self-hosted AI image/video studio

Distilled in our own words from `open-higgsfield` (wide-trace/open-higgsfield).
No source text copied verbatim beyond short terms of art; no code copied.

## What it is
A self-hosted studio: one prompt bar drives image and video generation
across 38 models (Soul 2, Kling 3, Seedance 2.5, Wan, Flux, Ideogram,
Recraft, MiniMax, PixVerse, Grok, Qwen, LTX, and others). Each model declares
its own settings — aspect ratio, resolution, duration, audio — and its media
roles (start frame, end frame, reference images). The studio itself is free;
generation is not — it runs against the owner's platform account.

## When to use it
- The brief needs a specific named model (e.g. a Kling-style motion clip, a
  Flux/Ideogram still) rather than any generated image.
- One job needs both stills and video from the same prompt bar.
- The brief needs start/end-frame control or reference-image conditioning.
- Use `generative-ai-studio.md` instead when the brief needs breadth over
  depth: many studios (lip sync, audio, cinema, workflows, agents) or a
  model the 38-model catalog does not carry. Never run both studios for the
  same generation — pick one, say which, and why.

## Run it
```bash
cd <clone>
npm install
npx next dev --port 3000 --hostname 127.0.0.1
```
Production is `npm run build` then `npm start`. Bind loopback only
(`127.0.0.1`); no public exposure without the owner's explicit word. The
model catalog is the source of truth (`src/generation/catalog/` — a new
model is a new catalog file, no studio changes). Generation is one object
`{ model, prompt, media, settings }` → server action → `POST /{model}`,
status via `GET /requests/{id}/status`. History persists in the browser
(IndexedDB, 60 records; favorites never age out).

## Keys — the owner's step, never the agent's
- Generation needs the owner's platform key in `id:secret` form, entered by
  the owner in the studio's "Add key" modal (stored in an httpOnly cookie
  server-side). **Secure Vault only for any key handoff — never in chat,
  files, URLs, or git. Never invent a key, never ask the owner to paste one
  in chat.**
- Server-only env vars: `HF_API_BASE_URL` (generation API origin) and
  `OPEN_HIGGSFIELD_READ_WRITE_TOKEN` (uploads). Without the blob token,
  text-only generation still works; file uploads need it.
- No key, no generation. Never claim a model rendered something when no key
  was set.

## Model and batch discipline
- Pick the model from the catalog, not from memory: check its declared
  aspect ratio, resolution, duration, and audio support before promising a
  look. A model that does not declare audio does not get an audio promise.
- Batch at most 4 per generation. Small batch first (1 clip) to prove the
  look, then the rest — never a full batch on an unproven prompt.
- **Cost per batch, before generating:** show the owner the per-batch cost
  for the chosen model and batch size, and get their explicit yes before
  generating. Generation spend only on the owner's word. No cost shown, no
  generation.

## Verify before ship
- Watch the generated file end to end (ffprobe + frame watch, per the
  skill's verification step) before it enters any edit or delivery. A
  generation that "completed" is not a verified clip.
- Generated media is draft/production material only. **No posting or
  publishing without the owner's explicit yes** — this skill never
  auto-posts, auto-uploads, or goes live.

## Honest limits
- **No LICENSE file in the upstream repo** — self-host / personal use only.
  Do not redistribute the studio or claim rights over it. Commercial use is
  the owner's call after a license check.
- Uploads go to Vercel Blob as public URLs — no private or sensitive media
  through uploads.
- Generation quality and cost depend on the owner's platform key and the
  upstream API, not on the studio. The studio cannot make a model better
  than its upstream, and it cannot generate for free.
- The hosted version (openhiggsfield.ai) uses the same key model; local
  self-hosting is the default here unless the owner asks otherwise.
