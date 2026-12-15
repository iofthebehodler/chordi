# Development notes

- v34: MAESTRO v156 chord-suffix parity, improved two-line splitting, centering and consistent chord-label font sizing; v33 playback unchanged. Maintainer reports successful hardware operation.
- v33: MONO dominant tiles use charcoal interiors with thin outlines, preserving the bright last-played indicator; held-chord edit retriggering confirmed on hardware.
- v32: restore diminished-symbol contrast and distinct MONO outline weights.
- v31: neutral grayscale palette and minor-major seventh label stacking; hardware validated. v30 was discarded after a firmware installation stall.
- v29: secondary playback Shift settings, diminished major-seventh stacking and revised MONO categories; hardware validated.
- v28: adaptive melody mapping from MAESTRO v156, four-value main menu, encoder 3 turn selects CHORDS / MELODY and click confirms PUSH; restrict automatic edit retriggering to chord-edit encoders 1–3.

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

CHORDI retains internal ID `maestroxy`. The current private development baseline is v34. This public repository remains documentation and graphics only; compiled distribution requires separate validation.
