# Owner report (GifStudio)
With an animated WebP or an AVIF as the base, Render looks successful and the download is an empty GIF (0 bytes). Inputs the app cannot use should never produce an empty file.

# Change
1. A render whose FFmpeg run fails (non-zero exit code) or produces an empty output must fail, and the failure shows FFmpeg's own message.
2. When FFmpeg cannot open the base, decode it in the browser into PNG frames and retry the render from that image sequence, so animated WebP and AVIF bases produce an animated GIF. An input the browser cannot decode either reports that instead of doing nothing.
3. The download control is a button, not an href-less anchor, and the loading hints stay positioned correctly on a scrolled page.

# Interface (the owner's tests call exactly this)
- `GifRenderer.render` takes `{ id, base, overlay, filterGraph, loop?, extraFiles?, inputArgs? }`. `base`/`overlay` are `GifRenderSource = { name: string; data: FileData; writePath?: string }`: the source is written to `writePath` when given (FFmpeg then opens `name`, e.g. an image2 pattern such as `frame-6-%04d.png`), else to `base-<id>.<ext>` / `overlay-<id>.<ext>` (`<ext>` from the name, `bin` when none), which FFmpeg opens. `extraFiles` (also `GifRenderSource[]`) are written under their own names before the run. `inputArgs: { base?: string[]; overlay?: string[] }` go right before that input's `-i`.
- The exec arguments are `[...inputArgs.base, '-i', <base>, ...inputArgs.overlay, '-i', <overlay>, '-filter_complex', filterGraph, '-loop', String(loop ?? 0), 'rendered-<id>.gif']`.
- A non-zero exit rejects with `FFmpeg exited with code <n>.` (plus FFmpeg's last log lines, if you collect them); a zero-byte output rejects with `FFmpeg wrote an empty GIF.`.
- Afterwards, success or failure, delete the written files in the order base, overlay, each extra file, output.

# Acceptance
Renderer unit tests for the failure cases (`src/lib/GifRenderer.test.ts`); `npm run lint`, `npm run check` and `npx vitest run` green.
