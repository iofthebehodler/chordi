# CHORDI

A chord and melody player for the Teenage Engineering OP-XY, ported and extended from Faust (LaP0573)'s Maestro for OP-1 Field.

**Development baseline: CHORDI v27 · target OS 1.2.1 · tested with locally merged SDK 1.46**

v27 improves the readability of all 19 Shift-menu voicing labels, spelling out OPEN, DROP 2, DROP 3 and SPREAD and separating inversion numbers with spaces. Voicing algorithms and saved IDs are unchanged. It retains v26 track-focus isolation, v25 independent left/right octave shifts and the softened MONO palette from v24. The maintainer reports successful hardware testing with SCALES+ v5 (palette fix) and the selected community collection using SDK 1.46 and experimental expanded memory.

## QUICK START GUIDE

CHORDI has three settings screens: the main menu, the Shift chord-editing menu and the playback settings menu. Encoders are numbered 1–4 from left to right. These controls apply while the CHORDI interface is focused.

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
- Turn = melody black-key method selection.
- Click = toggle MELODY / CHORD mode (confirm PUSH instead when a chord assignment is pending).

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

Shift + right-hand piano key selects the root of the selected chord chromatically.

### 3. BASS / ARP SETTINGS MENU (PLAYBACK SETTINGS)

*Access or exit with a single encoder 4 click. Available settings depend on the selected playback mode.*

| Encoder turn | CHORD / B+CH | BASS | ARP |
| --- | --- | --- | --- |
| 1 | Strum | Bass pattern | Arp pattern |
| 2 | Strum order | Rate | Rate |
| 3 | FEEL (humanize) | FEEL (humanize) | FEEL (humanize) |
| 4 | SKIN (COLOR / MONO) | Note length | Gate length |

Unlike MAESTRO v139, CHORDI v27 has no separate fourth playback Shift menu: shifted encoder turns in playback settings adjust the same parameters. Click encoder 4 to return to the main menu before double-clicking it to mute.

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

These historical photographs do not depict every v27 change. The photographs predate the final visible rename; the browser photo also predates the final DELETE ? spacing adjustment.
