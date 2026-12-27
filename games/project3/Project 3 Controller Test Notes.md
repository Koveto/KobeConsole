# Project 3 controller test notes

Source: Kobe's nine manually recorded diagnostic trials. These are observed raw Pygame mappings, not universal device mappings.

## Device identities

| Platform | Controller | Pygame name | GUID | Buttons / Axes / Hats | Input working? |
|---|---|---|---|---|---|
| Raspberry Pi | PowerA Core (Plus) Wired | PowerA Core (Plus) Wired Controller | `0300c6a9d620000011a7000011010000` | 14 / 4 / 1 | Yes |
| Raspberry Pi | Switch 2 Pro | Nintendo Switch 2 Pro Controller | `030002697e0500006920000011010000` | 21 / 4 / 0 | No input events observed |
| Raspberry Pi | Switch 1 Pro | Nintendo Pro Controller | `0300bb977e0500000920000011810000` | 14 / 4 / 1 | Yes |
| Windows | PowerA Core (Plus) Wired | PowerA Core (Plus) Wired Controller | `0300c6a9d620000011a7000000026800` | 20 / 6 / 0 | Yes |
| Windows | Switch 2 Pro | If_Hid | `0300bbe87e0500006920000000000000` | 21 / 4 / 0 | Yes |
| Windows | Switch 1 Pro | Not detected | N/A | N/A | No |

## Buttons (physical labels)

| Input | Pi PowerA | Pi Switch 1 | Windows PowerA | Windows Switch 2 |
|---|---:|---:|---:|---:|
| A | 2 | 1 | 0 | 1 |
| B | 1 | 0 | 1 | 0 |
| X | 3 | 2 | 2 | 3 |
| Y | 0 | 3 | 3 | 2 |
| L | 4 | 5 | 9 | 12 |
| R | 5 | 6 | 10 | 4 |
| ZL | 6 | 7 | axis 4 | 13 |
| ZR | 7 | 8 | axis 5 | 5 |
| Minus | 8 | 9 | 4 | 14 |
| Plus | 9 | 10 | 6 | 6 |
| Home | 12 | 11 | 5 | 16 |
| Screenshot | 13 | 4 | 15 | 17 |
| Left stick press | 10 | 12 | 7 | 15 |
| Right stick press | 11 | 13 | 8 | 7 |
| D-pad right | hat (1,0) | hat (1,0) | 14 | 9 |
| D-pad down | hat (0,-1) | hat (0,-1) | 12 | 8 |
| D-pad left | hat (-1,0) | hat (-1,0) | 13 | 10 |
| D-pad up | hat (0,1) | hat (0,1) | 11 | 11 |

All four working mappings: left stick X axis 0 left negative; right stick X axis 2 right positive. Pi PowerA, Pi Switch 1, and Windows PowerA: left stick Y axis 1 up negative, right stick Y axis 3 down positive. Windows Switch 2: left stick Y axis 1 up positive, right stick Y axis 3 down negative.

Windows PowerA ZL: axis 4 observed +1 then -1. ZR: axis 5 observed -1, +1, -1. Capture idle and pressed readings separately before finalizing trigger polarity.

Windows Switch 2 extra controls: C reported button 12 (conflicts with L reported button 12; verify), back-left 19, back-right 18, screenshot 17. This diagnostic conflict must be resolved before binding C.

## Trials

1. Pi PowerA with keyboard and mouse: one controller, instance 0; input works.
2. Pi Switch 2 Pro with keyboard and mouse: detected, instance 1, but no input events; attempts to connect to Switch 2 console; reconnecting assigned instances 2 and 3.
3. Pi Switch 1 Pro: instance 4, all listed inputs work.
4. Pi Switch 1 and Switch 2: instances 5 and 6; only Switch 1 generates inputs.
5. Pi Switch 1 and PowerA: two devices, both generate correctly attributed input events.
6. Windows PowerA: instance 0, input works.
7. Windows Switch 2 Pro: instance 1, input works; Home opens Steam.
8. Windows Switch 1 Pro: no controller detected.
9. Windows Switch 2 and PowerA: both detected and generate input events, with separate instance IDs.

## Architecture decisions to consider

- Preserve Project 3 standalone portability: do not import parent KobeConsole files.
- Share reusable input code by copying a versioned package into each app or by packaging it as an optional dependency with local fallback; do not create an unconditional parent import.
- Identify profiles by GUID plus platform and allow user remapping.
- Track connected devices by instance ID; persist preferences by stable profile identity, never transient instance ID.
- Support keyboard/controller assignment per local player, including keyboard plus controller.
- Keep default mapping definitions tracked; keep user overrides and diagnostic logs untracked.
- Ignore runtime files in Git before generating them; verify `git status` and the existing Pi update utility.
- Switch 2 on Pi needs device/protocol diagnosis before any button remapping can work.
