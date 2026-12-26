# Lian 2D Rig Plan and Integration Decision

## Decision
Use Mesh Avatar Studio as the primary candidate for Lian's 2D illustration rig. Keep Talking Avatar as a separate fallback/benchmark for GLB models with Oculus viseme morph targets. Do not combine the engines until a concrete integration test proves a benefit.

## Why this direction
Mesh Avatar Studio is designed to turn one illustration into a layered 2D mesh avatar. Its workflow supports head pose, gaze, blinking, breathing, hair/accessory motion, drawn eye and mouth variants, and export to a single `.mavatar` file. The browser runtime accepts a `.mavatar` file and exposes pose, expression, speaking, and voice-level controls.
The Talking Avatar engine is a different path: it requires a GLB with facial morph targets (including the Oculus viseme set for full lip-sync). It can analyze a MediaStream, but does not provide natural head/gaze movement in its standard interface.

## Current assets
- Approved portrait: `public/layan-avatar.png`.
- Additional cutout/mask files exist at repository root: `lian_cutout_transparent.png` and `lian_alpha_mask.png`.
- No verified Lian `.mavatar` or Lian GLB rig is present yet.
- The approved portrait must remain the identity reference. Do not replace her face or redesign her appearance.

## Rig preparation checklist
1. Use the approved portrait as the source illustration.
2. Confirm the transparent cutout is clean around hair, shoulders, and clothing.
3. Prepare editable parts/masks for face, neck, rear hair, front hair, left/right eye regions, eyebrows, and mouth.
4. Define stable anchor points for head pivot, eye centers, mouth center, jaw, and hair physics.
5. Build natural neutral, blink, and mouth poses. Add drawn closed-eye and mouth-shape variants where the Studio workflow supports them.
6. Review head turns, eye gaze, blink closure, mouth opening, and hair/accessory follow-through in Studio.
7. Export the finished avatar as `.mavatar`.
8. Load it in `public/lian-mesh-test.html` and test a local audio clip and microphone input.
9. Only after those tests, connect the actual incoming Gemini Live audio stream and measure lip-sync delay.

## Browser test harness
`public/lian-mesh-test.html` is a standalone player for a Studio-exported `.mavatar` file. It supports local file loading, audio-element lip-sync, and microphone-stream lip-sync. It does not create a rig and does not connect to Gemini Live.

## Important technical details
- The Mesh Avatar Studio website documents `mesh-avatar-element` as an embeddable custom element and `connectAudio(audioElementOrMediaStream)` for audio-driven lip sync.
- The direct runtime exposes `loadMeshAvatar`, `setExpression`, `setParameters`, `setSpeaking`, and `setVoiceLevel`.
- Audio and camera processing in the Studio Live workflow are described as local to the user's machine.
- The Talking Avatar engine's stream method plays the attached stream itself. Do not separately play the same stream elsewhere or it may produce duplicate audio.

## Acceptance gates
- [ ] A real Lian `.mavatar` exists and loads.
- [ ] Lian's identity and facial proportions remain faithful to the approved image.
- [ ] Idle motion, blink, gaze, and gentle head movement look natural.
- [ ] Arabic speech audio drives mouth motion acceptably.
- [ ] Android browser performance is acceptable on a weak connection.
- [ ] Incoming Gemini Live audio, not microphone input, drives the final avatar.
- [ ] User approves before any merge to `main` or Render deployment change.

## References
- Mesh Avatar Studio: https://shinshin86.github.io/mesh-avatar-studio/
- Mesh Avatar Studio repository: https://github.com/shinshin86/mesh-avatar-studio
- Talking Avatar repository: https://github.com/interviewflowai/talking-avatar
