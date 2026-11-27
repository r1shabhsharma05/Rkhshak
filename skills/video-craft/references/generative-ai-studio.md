# Generative AI Studio — self-hosted multi-studio media generation

Distilled in our own words from `open-generative-ai`
(Anil-matcha/Open-Generative-AI, MIT). No source text copied verbatim beyond
short terms of art; no code copied. License notice kept with any reuse, per
MIT terms.

## What it is
A self-hosted AI media studio: 600+ models across 14 studios — Image,
Video, Audio, AI Clipping, Vibe Motion, Lip Sync, Cinema, Marketing,
Workflows, Agents, Design Agent, Apps, MCP & CLI. The studio is the UI;
MuAPI runs the models underneath. The studio itself is free; generation
runs against the owner's MuAPI account.

## When to use it
- The brief needs breadth: several media kinds in one job (image + video +
  audio, lip sync, clipping, cinema-style sequences).
- The brief needs a workflow, agent, or design-agent path rather than a
  single prompt-to-clip generation.
- The brief needs a model outside the 38-model Higgsfield catalog.
- Use `higgsfield-studio.md` instead when the brief names a specific model
  in its catalog, or needs start/end-frame control from one prompt bar.
  Never run both studios for the same generation — pick one, say which,
  and why.

## Run it
```bash
cd <clone>
npm install
npm run build:packages
npx next dev --port 3001 --hostname 127.0.0.1
```
Port 3001 is used because the Higgsfield studio uses 3000; run both at
once only when a job genuinely needs both, and say so. A full setup script
exists (`npm run setup` = submodules + install + build:packages). Bind
loopback only (`127.0.0.1`); no public exposure without the owner's
explicit word. A hosted version exists (muapi.ai/open-generative-ai) and
desktop apps exist for macOS/Windows/Linux — local self-hosting is the
default here unless the owner asks otherwise.

## Keys — the owner's step, never the agent's
- Generation needs the owner's MuAPI account and API key. **Secure Vault
  only for any key handoff — never in chat, files, URLs, or git. Never
  invent a key, never ask the owner to paste one in chat.**
- Credits and pricing live in the owner's MuAPI account; a free account is
  the starting point. White-label/resell plans exist — the owner's call
  only; never sign up or pay without their explicit yes.
- No key, no generation. Never claim a model rendered something when no key
  was set.

## Studio and batch discipline
- Pick the studio first (Image, Video, Audio, Lip Sync, Cinema, Workflows,
  and so on), then the model inside it — a model picked without its studio
  is a guess. Check the model's declared inputs and outputs before
  promising a result.
- Small batch first (one generation) to prove the look and the cost, then
  the rest — never a full batch on an unproven prompt.
- **Cost per batch, before generating:** show the owner the per-batch cost
  for the chosen model and batch size, and get their explicit yes before
  generating. Generation spend only on the owner's word. No cost shown, no
  generation.

## Verify before ship
- Watch the generated file end to end (ffprobe + frame watch, per the
  skill's verification step) before it enters any edit or delivery. A
  generation that "completed" is not a verified clip.
- Audio from this studio still passes the skill's audio gate: probe every
  segment, resample all to one mix rate, verify the assembled mix (see
  `watch-voice-audio.md`).
- Generated media is draft/production material only. **No posting or
  publishing without the owner's explicit yes** — this skill never
  auto-posts, auto-uploads, or goes live.

## Honest limits
- Heavy install: over a thousand packages plus submodules (workflow, agent,
  design-agent, and related packages). The dev server compiles routes on
  demand — the first hit is slow. Do not promise a fast cold start.
- The upstream markets itself as having no content filters on its model
  routing. That is the upstream's claim, not this skill's promise:
  generation still follows the owner's standing rules and the platform's
  own limits.
- Generation quality and cost depend on the owner's MuAPI account and the
  upstream models, not on the studio. The studio cannot make a model
  better than its upstream, and it cannot generate for free.
