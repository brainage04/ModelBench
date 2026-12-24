# Owner request (frontier task, GifStudio and Who is this)
1. Who is this: replace Zoom with a square crop on the picture, and add an editor frame where the picture is dragged and resized relative to the tracked face (Size, Offset X and Offset Y).
2. GifStudio: an overlay crop, applied with FFmpeg's crop filter.
3. Both pages share one box editor: put the geometry in `src/lib/boxGeometry.ts` (pure functions, unit tested in `src/lib/boxGeometry.test.ts`: clamping a box inside its bounds, moving and resizing from a handle, keeping a square crop square, converting between display and source pixels) and the pointer handling in `src/scripts/boxEditor.ts`.
4. Selects draw their own arrow so their text lines up with the other fields.

# Interface (the owner's tests call exactly this)
`src/lib/boxGeometry.ts` exports `Box = { x, y, width, height }` and:
- `resizeBox(start: Box, direction: 'n'|'ne'|'e'|'se'|'s'|'sw'|'w'|'nw', dx: number, dy: number, { limits, contain?, aspect? }): Box`, where `limits = { minWidth, minHeight, maxWidth, maxHeight }`. The edge or corner opposite the handle stays put. Width and height stay within the limits and, with `contain = { width, height }`, the box stays inside the whole space, the rectangle from (0, 0) to (width, height), so the box's own x and y count against it. With `aspect` (width/height), a corner handle keeps that ratio, led by the side that changed more, then the box is scaled down into the maxima and up to the minima; edge handles ignore `aspect`.
- `moveBoxInside(box: Box, dx: number, dy: number, space: { width, height }): Box`, the box moved by (dx, dy) and clamped inside the space.

# Acceptance
`npm run lint`, `npm run check` and `npx vitest run` green.
