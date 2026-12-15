# CHORDI

A chord and melody player for the Teenage Engineering OP-XY, ported and extended from Faust (LaP0573)'s Maestro for OP-1 Field.

**Development baseline: CHORDI v34 · target OS 1.2.1 · tested with locally merged SDK 1.46**

v34 aligns chord nomenclature with MAESTRO v156 and improves label sizing, centering and two-line layout. It retains adaptive melody mapping, four settings screens, chord-edit retriggering for held chords and the five-category MONO palette. The maintainer reports successful hardware operation of v34 on the combined local SDK 1.46 firmware with SCALES+ v5 (palette fix) and experimental expanded memory.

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

For further details, see the [user manual](MANUAL.md).

![Earlier development interface (v15)](screenshots/color-v15.jpg)

CHORDI combines a customizable twelve-chord palette with twelve context-sensitive harmonic suggestions or melody notes. Explore 360 factory sets, store up to twenty custom sets, and play chords, bass, bass plus chords, or arpeggios. COLOR and MONO skins are available.

- [User manual](MANUAL.md)
- [Distribution and SDK integration](INTEGRATION.md)
- [Development notes](CHANGELOG.md)

## Installation status

This repository is a documentation and graphics supplement, **not an installable machine**. The planned distribution is a compiled Open-XY site bundle, subject to the original author's permission and SDK compatibility. No stock firmware, private Maestro library, harmony engine, or compiled player is included. Do not upload private build archives here.

## Credits

Original Maestro: [Faust / LaP0573](https://github.com/LaP0573). OP-XY port, interface and extensions: iofthebehodler. Framework: [Open-XY](https://github.com/etcetc000/open-xy). Independent community project, not affiliated with Teenage Engineering.

The graphics are provided for review; no rights are granted to the original private source or stock firmware. Compiled distribution requires separate permission.

![Earlier hardware browser photo (v21)](screenshots/browser-v21.webp)

These historical photographs do not depict every v34 change. The photographs predate the final visible rename; the browser photo also predates the final DELETE ? spacing adjustment.
