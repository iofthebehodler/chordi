# CHORDI user manual

Describes the private v27 development baseline, hardware-tested by the maintainer in a combined SDK 1.46 firmware build. Installation from the public builder is not available yet.

## Main page

| Encoder | Turn | Click | Double click |
|---|---|---|---|
| 1 | Key | Clear held left slot / restore current set | — |
| 2 | Factory set | Open browser | SAVE ? |
| 3 | Melody method | CHORDS / MELODY; confirm PUSH first | — |
| 4 | CHORD / BASS / B+CH / ARP | Settings | Mute left chords |

In CHORDS mode, right tiles audition related chords. In MELODY mode, right keys play notes mapped from the last left harmonic anchor; encoder 3 selects SCALE, EXTEND, BLUES, APPR or HYBRID. The method label is hidden in CHORDS. The last played chord remains in the central display, with its note count and selection ring. Muting left chords preserves harmonic selection and melody mapping while silencing left playback; right playback is unaffected. In COLOR, muted tiles are darker grey with dark text; MONO retains dim outlines.

## Assign and edit

Hold a right chord key and tap a left tile, then press encoder 3 while PUSH is shown. Hold a left tile and click encoder 1 to clear it. With no held tile, encoder 1 restores the loaded set (or cancels a pending assignment). Shift + encoder turns edit register, quality and extension of the targeted chord; Shift + encoder 4 controls HOLD. Minus/plus shifts the right-side notes or chords down/up one octave. Shift + minus/plus shifts the left-side chords down/up one octave. The two offsets are independent (−3 to +3 octaves); existing per-tile Shift-menu octave controls remain unchanged. The scale label has no octave suffix. Use the labels on the Shift page.

### Shift-menu voicing labels

Turn encoder 1 while holding Shift to select one of the 19 register and voicing states. The v27 display uses the following labels, in existing selection order:

| Family | Displayed values |
|---|---|
| Conventional | -1 ROOT, -1 INV 1, -1 INV 2, 0 ROOT, 0 INV 1, 0 INV 2, +1 ROOT |
| Open | OPEN ROOT, OPEN INV 1, OPEN INV 2 |
| Drop 2 | DROP 2 ROOT, DROP 2 INV 1, DROP 2 INV 2 |
| Drop 3 | DROP 3 ROOT, DROP 3 INV 1, DROP 3 INV 2 |
| Spread | SPREAD ROOT, SPREAD INV 1, SPREAD INV 2 |

ROOT means root position; INV 1 and INV 2 mean first and second inversion. The longer labels replace abbreviated display text only: the voicing algorithms, selection order and saved values are unchanged. No new WIDE family was added.

## Track focus

Manual CHORDI controls (Shift, encoders, octave buttons, editing, mute and preset selection) act only while the CHORDI interface is focused. Operating another track does not modify a background CHORDI instance. Background playback continues normally.

## Browser and MINE

Click encoder 2 in the main menu. Turn encoder 1 to browse categories; click it to toggle a filter. Genres combine by union; selected moods narrow the results. No filter displays all sets. Turn encoder 2 to highlight a matching set and click it to load and return. Encoder 3 is unused. Encoder 4 is only used for MINE deletion.

Double-click encoder 2 on the main page, then click again within three seconds while SAVE ? blinks. The first empty MINE slot is used. FULL means all twenty slots are occupied. To delete, highlight a MINE entry in the browser; click encoder 4 once to arm DELETE ?, again to confirm. Moving the selection or waiting three seconds cancels deletion. Factory entries cannot be deleted. Allow several seconds for user storage to write before turning off the device.

## Settings

Click encoder 4 to open or close. Settings vary with playback mode. CHORD and B+CH expose strum, order, FEEL and skin; BASS and ARP expose their rhythmic controls. Rates include straight and triplet subdivisions. COLOR and MONO change the interface, not the notes. MONO uses a softened brightest tile fill to improve selection-outline visibility. B+CH combines chord playback with bass.

## Notation

Major triads have no suffix; m = minor, M7 = major seventh, 7 = dominant seventh, ° = diminished, ø7 = half-diminished, + = augmented, sus = suspended fourth, sus2 = suspended second. Longer labels can stack. Flats use b. Center dots count chord notes. Back up projects and user storage before changing experimental firmware.
