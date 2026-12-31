# Banana renderer demo for CPM-o Desktop
[Upstream discussion #41](https://github.com/OpenBMB/CPM-o-Desktop/issues/41) · [Renderer host PR #42](https://github.com/OpenBMB/CPM-o-Desktop/pull/42)

This **optional AGPL-3.0-only** demo integrates the actual Banana Live2D Player 0.18.0 with the existing CPM-o Desktop pet host. It is kept separate from the upstream Apache-2.0 host contribution. The default role is **Aster**, an original 42-layer full-person 2.5D avatar. Its hand-authored vector layer generator, editable SVGs, PNGs, and rig manifest are all included; it contains no third-party illustration or IP.

The demo uses all the existing pet controls, session status, pointer gaze, tap/wake, alpha hit-testing, and actual playback RMS. It does not start another model or implement another harness. There is no remote script loader. The source-build installer explicitly registers one trusted adapter. An actor package remains data.

## Offline acceptance evidence

![Aster in the real CPM-o pet view](evidence/aster.png)

![Pointer gaze in the same actual pet view](evidence/gaze.png)

![Actual speaking and background-task UI driven by synthetic PCM and mock events](evidence/speaking.png)

[Machine-readable acceptance output](evidence/results.json): 0.235 observed playback RMS, interruption reduced RMS to zero while the simulated background task remained running, final idle, no JavaScript page errors.

## Reproduce (isolated source build)
Requires Node 22+, pnpm 11.7.0, npm and Chrome/Chromium. Do not run in your ordinary instance or deploy the combined demo as a closed-source binary.
```sh
git clone --branch pet-renderer-contract https://github.com/2217173240/CPM-o-Desktop.git cpmo-demo-host
git -C cpmo-demo-host checkout --detach 156932f8790d90b445ed374a42436170db17ccaf534a4a068a2041c3102d3982
git clone https://github.com/2217173240/cpmo-banana-pet-demo.git
cd cpmo-banana-pet-demo
npm ci --ignore-scripts
npm run install-demo -- ../cpmo-demo-host
cd ../cpmo-demo-host
pnpm install --ignore-scripts --frozen-lockfile --filter @cpmo/admin-web...
pnpm --filter @cpmo/protocol build
PORT=46792 pnpm --filter @cpmo/admin-web dev --host 127.0.0.1
```

In a regular development instance select **Aster · Banana demo** from the original role menu. To verify completely offline (no actual model, no mic permissions, no real task execution), open a separate terminal in this repo:
```sh
CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" npm run verify
# Linux: use your installed Chrome/Chromium executable path
```
The test opens the real /pet.html entry, selects the role, observes the original session lifecycle through mocked service frames, feeds a **synthetic non-musical** PCM signal into CPM-o's actual playback queue, measures its actual RMS, interrupts, verifies stale same-turn audio is discarded while the task is running, and returns to idle. Results and screenshots go to out/. No physical microphone, account, model or external network call is required during verification. The avatar code is a prototype; native shell and real model acceptance are future work.

## Original character source

Aster has 42 separately bound body, hair, face, eye/eyelid, brow, highlight, mouth, and accessory parts. Regenerate from source with Python/Pillow and Chromium:

```sh
python3 fixture-human/art.py
CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" node scripts/render-fixture.mjs
python3 fixture-human/crop.py
```

The rendering test uses the generated rig and real WebGL2 player; the pictures above are screenshots, not static concept art.

## License and separation
This adapter/demo is AGPL-3.0-only. Banana Live2D Player 0.18.0 is also AGPL-3.0-only; its original source is [banana-live2d/banana-live2d-player](https://github.com/banana-live2d/banana-live2d-player), the exact npm release is pinned by package-lock.json. CPM-o Desktop retains its Apache-2.0 license in its own checkout. The original Aster fixture is distributed with this licensed demo source; see [fixture notice](fixture-human/NOTICE.md). No studio-bundled user character art or restricted runtime has been copied here.

The installer builds and copies a local demo adapter into the isolated source tree for testing; this is not a proposal to merge AGPL code into the Apache upstream. If you distribute or remotely serve a combined build, satisfy all applicable AGPL corresponding-source obligations and review the runtime and art rights separately. The upstream contribution supplies only a license-neutral interface.
