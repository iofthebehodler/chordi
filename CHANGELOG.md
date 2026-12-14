# Development notes

- v27: expand all 19 Shift-menu register/voicing labels with explicit spaces and full OPEN, DROP 2, DROP 3 and SPREAD names; use INV 1 and INV 2. Only the display label table changes relative to v26; no new voicing or saved-state change. Maintainer reports successful hardware testing of the combined SDK 1.46 build with SCALES+ v5 palette fix and the selected community collection (expanded memory).

- v26: isolate manual controls to the focused CHORDI interface; preserve background playback and v25 octave behavior. Local SDK tests (153) and three host suites passed; device validation not confirmed.
- v25: independent right-side octave shifts using minus/plus and left-side shifts using Shift + minus/plus; preserve per-tile octave controls and remove the octave suffix from the scale label.
- v24: SDK integration work and softened brightest MONO tile fill for improved outline visibility.

- v23: left-only harmonic mute; silent selection still drives melody and history; darker COLOR fills and dim MONO tiles.
- v22: encoder 3 mode toggle, encoder 4 settings and mute, SAVE ? capitalization and DELETE ? clearance.
- v21: double-click save, MINE-only deletion, confirmation timers and grey row highlights.
- v19–20: Field-style multi-filter two-column browser.
- v18: persistent device-wide twenty-slot user library.
- v14–17: adaptive chord notation, last-played history, larger text and single selection ring.

CHORDI retains internal ID `maestroxy`. The current private development baseline is v27. This public repository remains documentation and graphics only; compiled distribution requires separate validation.
