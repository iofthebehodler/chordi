# CHORDI user manual

Describes the private v34 development baseline, hardware-tested by the maintainer in a combined SDK 1.46 firmware build. Installation from the public builder is not available yet.

## QUICK START GUIDE

CHORDI has four settings screens: the main menu, the Shift chord-editing menu, the playback settings menu and its secondary Shift menu. Encoders are numbered 1–4 from left to right. These controls apply while the CHORDI interface is focused.

### 1. MAIN MENU

**Encoder 1**
- Turn = musical key / scale selection.
- Click = restore the loaded chord set, or cancel a pending assignment.
- Hold a left-hand chord key + click = clear that slot.

**Encoder 2**
- Turn = chord set selection.
- Single-click = enter chord set browser.
- Double-click = save custom chord set; click once more within three seconds to confirm blinking SAVE ?.

**Encoder 3**
- Turn = CHORDS / MELODY mode selection.
- Click = confirm PUSH when a chord assignment is pending.

**Encoder 4**
- Turn = CHORD / BASS / BASS + CHORD (B+CH) / ARP selection.
- Single-click = enter playback settings.
- Double-click = mute / unmute left-hand chords.

### 2. SHIFT MENU

*Access by holding Shift while the main menu is displayed. Release Shift to return.*

- **Encoder 1 turn** = voicing selection.
- **Encoder 2 turn** = chord quality selection (MAJ / MIN / DIM / AUG / SUS2 / SUS4).
- **Encoder 3 turn** = chord type / extension selection (TRIAD through 13TH).
- **Encoder 4 turn** = chord FREE / HOLD.

Shift + right-hand piano key selects the root of the selected chord chromatically. Turning encoders 1–3 retriggers an actively held chord; encoder 4 and turns on other settings pages do not automatically retrigger it.

### 3. BASS / ARP SETTINGS MENU (PLAYBACK SETTINGS)

*Access or exit with a single encoder 4 click. Available settings depend on the selected playback mode.*

| Encoder turn | CHORD / B+CH | BASS | ARP |
| --- | --- | --- | --- |
| 1 | Strum | Bass pattern | Arp pattern |
| 2 | Strum order | Rate | Rate |
| 3 | FEEL (humanize) | FEEL (humanize) | FEEL (humanize) |
| 4 | SKIN (COLOR / MONO) | Note length | Gate length |

### 4. SECONDARY BASS / ARP SETTINGS MENU

*Hold Shift while playback settings are displayed; release Shift to return.*

| Encoder turn | BASS / B+CH | ARP |
| --- | --- | --- |
| 1 | Bass octave | Note set |
| 2 | Bass source note | Arp octave |
| 3 | Swing | Span (CHORDS) / Swing (MELODY) |
| 4 | — | CARRY / RESTART |

B+CH uses sustained bass accompaniment; swing applies to rhythmic bass playback. Click encoder 4 to return to the main menu before double-clicking it to mute.

### CHORD SET BROWSER

*Access with a single encoder 2 click from the main menu.*

- **Encoder 1:** turn = navigate filters; click = toggle filter.
- **Encoder 2:** turn = browse chord sets; click = load selected set and return.
- **Encoder 3:** unused.
- **Encoder 4:** click = arm DELETE ? for a MINE set; click again within three seconds to confirm.

### Chord assignment and octaves

- Hold a right-hand chord key and tap a left-hand destination key; click encoder 3 while PUSH is displayed to confirm.
- Minus / plus = right-side octave down / up.
- Shift + minus / plus = left-side octave down / up.

For further details, see the detailed sections below.

## Main page

| Encoder | Turn | Click | Double click |
|---|---|---|---|
| 1 | Key | Clear held left slot / restore current set | — |
| 2 | Factory set | Open browser | SAVE ? |
| 3 | CHORDS / MELODY | Confirm PUSH | — |
| 4 | CHORD / BASS / B+CH / ARP | Settings | Mute left chords |

In CHORDS mode, right tiles audition related chords. In MELODY mode, right keys play notes mapped from the last left harmonic anchor; the adaptive mapping follows MAESTRO v156, with no selectable black-key method. The last played chord remains in the central display, with its note count and selection ring. Muting left chords preserves harmonic selection and melody mapping while silencing left playback; right playback is unaffected. In COLOR, muted tiles are darker grey with dark text; MONO retains dim outlines.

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

Click encoder 4 to open or close. Settings vary with playback mode. CHORD and B+CH expose strum, order, FEEL and skin; BASS and ARP expose their rhythmic controls. Rates include straight and triplet subdivisions. COLOR and MONO change the interface, not the notes. MONO distinguishes major (bright fill), minor (middle fill), diminished (dark fill), dominant (charcoal fill with thin outline) and suspended (black fill with thin outline). The bright last-played outline remains distinct. COLOR melody tiles use neutral grayscale fills. B+CH combines chord playback with bass.

## Notation

Major triads have no suffix; m = minor, M7 = major seventh, 7 = dominant seventh, ° = diminished, ø7 = half-diminished, + = augmented, sus = suspended fourth, sus2 = suspended second. Chord suffixes follow MAESTRO v156; longer labels stack at meaningful boundaries with more consistent font sizing. For example, DbM7#5 is an augmented major seventh, and BbmM7 is a minor-major seventh. Flats use b. Center dots count chord notes. Back up projects and user storage before changing experimental firmware.
