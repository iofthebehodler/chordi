# CHORDI

A chord and melody player for the Teenage Engineering OP-XY, ported and extended from Faust (LaP0573)'s Maestro for OP-1 Field.

**Development baseline: CHORDI v27 · target OS 1.2.1 · tested with locally merged SDK 1.46**

v27 improves the readability of all 19 Shift-menu voicing labels, spelling out OPEN, DROP 2, DROP 3 and SPREAD and separating inversion numbers with spaces. Voicing algorithms and saved IDs are unchanged. It retains v26 track-focus isolation, v25 independent left/right octave shifts and the softened MONO palette from v24. The maintainer reports successful hardware testing with SCALES+ v5 (palette fix) and the selected community collection using SDK 1.46 and experimental expanded memory.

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
