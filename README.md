# Banana renderer demo for CPM-o Desktop

The original **39-layer DeepSeek-chan (DeepSeek 娘)** from LCLive2D runs in the existing CPM-o Desktop pet UI, with actual Banana Player rendering, gaze, tap, playback RMS, interruption, and background-task state.

[![35-second DeepSeek-chan integration demo — click to open the full HD video](evidence/deepseek-demo.gif)](evidence/deepseek-demo.mp4)

**[Watch full 720p MP4](evidence/deepseek-demo.mp4)** · [Upstream PR #42](https://github.com/OpenBMB/CPM-o-Desktop/pull/42) · [Discussion #41](https://github.com/OpenBMB/CPM-o-Desktop/issues/41)

*Actual browser recording; synthetic service events and PCM test input, no live model or physical microphone. Original whale-girl character: [上善无形 / 上善](https://space.bilibili.com/4456176); maid redesign and [illustration](https://www.pixiv.net/artworks/148186519): [ZipZipPipe](https://www.pixiv.net/users/18604994). Character demonstration media: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), non-commercial, unofficial fan art. [Original asset pack](https://github.com/Misakago/langcore-live2d-studio/tree/aed354ca372f03bfe33e3b733ba5a4d0ac8b54aa/public/characters/ai-deepseek) · [Original license](https://github.com/Misakago/langcore-live2d-studio/blob/aed354ca372f03bfe33e3b733ba5a4d0ac8b54aa/public/characters/ai-deepseek/LICENSE.md) · [Media credits](evidence/NOTICE.md).*

## About the integration

This optional adapter uses Banana Live2D Player 0.18.0 and reuses the original CPM-o Desktop role menu, session, controls, pointer gaze, motion, tap/wake, alpha hit-testing, and playback RMS without starting another model or harness. There is no remote script loader; the installer opts in to one trusted compile-time factory.

[Speaking screenshot](evidence/speaking.png) · [Gaze screenshot](evidence/gaze.png) · [Idle screenshot](evidence/deepseek-chan.png) · [Studio showcase](https://langcore-live2d-studio.togetherconsider.workers.dev/?char=ai-deepseek)

The [machine-readable acceptance output](evidence/results.json) records actual UI/pipeline tests: sustained real browser playback RMS 0.089, original interruption command led to RMS 0 while the simulated background task stayed running, then final idle; zero uncaught JS errors. The video records a separate actual test using locally synthesized TTS PCM. Neither uses a real model or microphone.

## Reproduce (isolated source build)

Requires Node 22+, pnpm 11.7.0, npm and Chrome/Chromium. Use a **separate** checkout. The original character role package is deliberately **not bundled** in this repository. Import it from its original public source for non-commercial evaluation, with its original license retained:

```sh
git clone --branch pet-renderer-contract https://github.com/2217173240/CPM-o-Desktop.git cpmo-demo-host
git -C cpmo-demo-host checkout --detach 156932f8790d90b445ed374a42436170db17ccaf534a4a068a2041c3102d3982
git clone --filter=blob:none --no-checkout https://github.com/Misakago/langcore-live2d-studio.git studio-source
git -C studio-source sparse-checkout set public/characters/ai-deepseek src/characters/ai-deepseek
git -C studio-source checkout --detach aed354ca372f03bfe33e3b733ba5a4d0ac8b54aa
git clone https://github.com/2217173240/cpmo-banana-pet-demo.git
cd cpmo-banana-pet-demo
npm ci --ignore-scripts
npm run install-demo -- ../cpmo-demo-host ../studio-source
cd ../cpmo-demo-host
pnpm install --ignore-scripts --frozen-lockfile --filter @cpmo/admin-web...
pnpm --filter @cpmo/protocol build
PORT=46792 pnpm --filter @cpmo/admin-web dev --host 127.0.0.1
```

The installer checks the upstream PR commit and the exact original rig, role metadata, and asset license Git blob hashes, then copies those asset bytes locally unchanged into the isolated pet role directory. It does not download or push assets. Select **DeepSeek 娘 · DeepSeek-chan** in CPM-o's existing role menu. Do not commit the copied assets or use them commercially.

For fully offline acceptance use another terminal in this demo repo:

```sh
CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" npm run verify
```

The test opens the actual /pet.html entry, selects the imported role, observes the original session lifecycle through mocked service events, feeds a synthetic non-musical PCM signal into CPM-o's actual playback queue, measures actual RMS, interrupts, verifies stale same-turn audio is discarded while the task runs, and returns to idle. Results and screenshots are saved to out/. No physical microphone, model, account or external network call is used in this verification. Native shell and real model acceptance remain future work.

## License and separation

The adapter and test scripts here are AGPL-3.0-only. Banana Live2D Player 0.18.0 is also AGPL-3.0-only ([source](https://github.com/banana-live2d/banana-live2d-player), npm release pinned in package-lock.json). CPM-o Desktop retains its Apache-2.0 license. The character art and any adaptation of its depiction in the demo media are separately CC BY-NC-SA 4.0, with the credits and source links above. No layered character asset files are redistributed here; reviewed source files are copied only to the local evaluation checkout. No commercial use or implied affiliation.

The installer is for an opted-in source build. It is not a proposal to merge AGPL code or CC-licensed character artwork into the Apache upstream, nor to execute downloaded role scripts. If distributing or remotely serving a combined build, comply with applicable AGPL corresponding-source obligations and all artwork terms independently. Upstream PR #42 remains a renderer-neutral host seam.
