# Compiled distribution proposal

Current development baseline: private v27. Local SDK integration, octave handling and focus isolation have progressed since the original audit; 153 SDK tests and three host suites passed for v26. The v27 label-only revision was built successfully against the locally merged SDK 1.46 with SCALES+ v5 palette fix and the selected community collection, retaining the known-good machine-number layout. The maintainer reports successful device testing. The build uses experimental expanded memory (3872 KiB reserved, reducing the stock application heap); it is not a general stability qualification.

The successful build reused the v26 machine declarations and substituted only the revised display label table. CHORDI declares `largeTexts: 1` and requires 248 text slots; the compatible SDK implements an opt-in budget of 256 slots for eligible players. SCALES+ v5 requires SDK 1.46. Reuse the verified SDK, exact collection, layout and palette-fix source rather than downgrading the SDK or disabling validation.

The following proposal records the original v23 audit and is not a claim that every listed issue remains unresolved. Public bundle compatibility and distribution approval remain unverified. Local firmware testing does not establish site-bundle compatibility.

Original audit basis: private v23 and SDK 1.44 pinned at `18d713cd4d0cb46acb6642a568af80f68097565b`; staging documentation reviewed at `583db737914339bedcb869be8e8b29a421c3ec6c`.

[Encrypted site bundle contract](https://github.com/etcetc000/open-xy/blob/staging/docs/catalog.md#encrypted-site-bundles) permits compiled distribution without publishing sources, but is not DRM. The site must list the bundle and its unlock file must be provided by an authorized distributor. A bundle cannot replace a site's shared SDK objects. No permission or inclusion has yet been obtained.

## Blockers and proposed general SDK changes

1. Native relative encoder counts (`Controls.turns` / `turned`, `turns_only`) already exist in 1.44. Migrate browser and settings turns to them. Move modal state and click discrimination to the player. A generic monotonic UI clock in Controls, and control-update delivery while idle, would avoid the current private frame-counter injection and support timeout/confirmation without musical-tempo dependence. Check encoder clicks while Shift and modal turns are active; preserve unrelated players' behavior.
2. Current shared players.cpp patch permits a nonempty Replace to re-create a root after a zero-tone Replace. Request an explicit opt-in rhythmic root lifecycle mechanism that preserves ownership during a rest, never revives released roots, and clears on reset. Validate held/latched roots, gate, release, retrigger and stop. Do not enable unrestricted root resurrection for other players.
3. The validator's standard retained text limit is 32; CHORDI uses 248 text slots, 348 nodes, 16 palette entries and 4 display-state bytes. A bounded opt-in extended player text budget is present in the locally tested SDK. This does not establish browser-kit compatibility. Review native and browser validation, memory use and performance. Do not simply disable limits.
4. The Apple Silicon local toolchain workaround authenticates an existing arithmetic archive; the official site release should use its reviewed release-host compiler. No manifest bypass or toolchain change is needed in the bundle itself if the official compiler provides the required runtime.
5. CHORDI uses projectState and globalState. Check whether the target site already links the same shared project/global objects and whether the combined kit satisfies seal/check. The exact service compatibility depends on the target site release; no successful seal yet.

## Proposed review sequence

Obtain Faust's permission for compiled machine distribution (including embedded chord data and preview Wasm if applicable). Ask Open-XY maintainers whether the generic SDK features and site bundle are welcome. Develop separate SDK-only PR(s) against staging with public synthetic player fixtures and no proprietary Maestro source. Migrate the private player and test native firmware, existing projects, MINE storage, both skins, and all gestures. Preserve the internal machine ID `maestroxy` and layout numbers; test the new display name against stock project restore because the stock player resolver also matches names.

With an approved site kit and release-host toolchain, export baseline and combined kits from the same SDK and collection/settings. Reserve the player's numbers with the site maintainer. Then use the documented command:

```sh
python -m tooling.site_bundle seal --site <site>/kit.json --combined <combined>/kit.json --unlock <authorized-unlock-file> --label 'CHORDI unlock file' --name chordi --out <folder>
python -m tooling.site_bundle check --site <site>/kit.json --bundle <folder>/chordi.json
```

The placeholders are intentional; no site kit or unlock file has been selected. A successful seal and check, maintainer acceptance of the bundle listing, and rights-holder approval are required before distribution. A normal source catalog entry cannot substitute for a site bundle. The compiled objects may be extractable: do not promise confidentiality against reverse engineering. No stock OS or full firmware image should be published.
