# Owner request (GifStudio)
Both asset panels should take either a GIF or a still image: a still image as the base, a GIF as the overlay, and the other way round. Today each panel accepts only one kind.

# Change
Validate both panels against one shared rule (an image MIME type or a known image file extension), for uploaded files and for remote URLs. The renderer must take named sources (`{ name, data }` style, so it knows each input's file name) and derive each temp file's extension from the source name, instead of assuming `.gif`. The download name follows the selected base instead of the bundled default.

# Interface (the owner's tests call exactly this)
`GifRenderer.render({ id, base, overlay, filterGraph, loop? })`, where `base` and `overlay` are `{ name: string; data: FileData }` (exported as `GifRenderSource`). Temp files are `base-<id>.<ext>` and `overlay-<id>.<ext>`, `<ext>` being the lower-cased extension of the source name, or `bin` when the name has none; the output stays `rendered-<id>.gif`. Every temp file is deleted after the run, success or failure, in the order base, overlay, output.

# Acceptance
`src/lib/GifRenderer.test.ts` covers the named sources and extensions; `npm run lint`, `npm run check` and `npx vitest run` green.
