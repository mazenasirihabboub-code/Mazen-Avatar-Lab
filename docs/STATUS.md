# Lian Avatar Lab — Engineering Status

## Safety boundary
- This branch is `lian-rig-prototype`.
- Do not merge or deploy to `main` until the owner approves after hands-on testing.
- The separate Mazen AI Platform repository is out of scope.

## Verified repository state
- `public/index.html` is the static preview page and displays the approved Lian image.
- `index.html` at the repository root is a separate prototype using a temporary TalkingAvatar 3D character.
- The approved Lian image is not currently rigged. No working Lian face rig or Lian GLB has been verified.
- The temporary prototype is not Gemini Live and must not be described as Lian animation.

## Current prototype change
The root prototype's microphone control now requests browser microphone permission with `getUserMedia`, passes the resulting audio stream to `TalkingAvatar.attachStream()`, and stops microphone tracks when the test is stopped or the page is closed. The audio remains local to the browser in this test.

## How to test the temporary engine
1. Open the root `index.html` prototype from a development preview served over HTTPS or localhost (microphone access is not generally available from an ordinary insecure HTTP origin).
2. Allow microphone permission.
3. Press **اختبار الميكروفون الحي** and speak. Check whether the temporary 3D face responds.
4. Press stop and confirm the microphone indicator turns off.
5. Also test the local audio-file control separately.

## Limitations
- This microphone test animates only the temporary 3D avatar, not Lian.
- It is not Gemini Live audio and does not establish the incoming Gemini Live stream integration.
- No browser/device test has yet been run after this code change.
- Lian still needs a genuine layered 2D rig or a suitable 3D model with facial blendshapes/morph targets.

## Acceptance gates before any deployment
- Confirm the microphone test works on the target Android browser.
- Build and validate Lian-specific mouth, eye, blink, gaze, and head-motion assets.
- Feed a real incoming Gemini Live audio stream into the avatar engine and verify lip-sync.
- Check mobile performance and graceful failure on weak connections.
- Obtain the owner's explicit approval before merging to `main` or changing Render deployment settings.


## 2D rig direction and harness
- Added `docs/LIAN-RIG-PLAN.md` selecting Mesh Avatar Studio as the primary 2D rig candidate, while keeping Talking Avatar as a separate GLB benchmark.
- Added `public/lian-mesh-test.html`, a standalone player for a Studio-exported `.mavatar` with local audio-element and microphone tests.
- The harness does not generate the rig and does not connect to Gemini Live.
- No Lian `.mavatar` has been produced or validated yet.
