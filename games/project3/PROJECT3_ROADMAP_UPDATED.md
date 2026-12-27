# Project 3 / KobeConsole Development Roadmap

**Checkpoint:** Revision 24 (last explicitly numbered revision; subsequent controller work tested). This is a living progress log. `[x]` means user-confirmed or tested; `[ ]` means open or pending verification. Do not mark prototypes complete merely because they compile.

## Priority 1: Cross-platform input and controller compatibility

### Completed and tested
- [x] Record nine raw Pygame controller trials on Windows and Raspberry Pi, including GUIDs and button/axis/hat differences (`project3_controller_test_notes.md`).
- [x] Verify PowerA wired on PC and Pi, original Switch Pro on Pi, and Switch 2 Pro USB on PC.
- [x] Verify two controllers generate independent instance IDs and inputs (Switch 1 + PowerA on Pi; Switch 2 + PowerA on PC).
- [x] Introduce GUID-specific profiles for known controllers in Project 3's local `input_manager.py`.
- [x] Fix disconnect crash; test unplugging/reconnecting PowerA and Switch 2 on PC.
- [x] Correct Switch 2 left-stick navigation threshold on PC.
- [x] Test keyboard/controller and two-controller action separation on PC and Pi using `local_input_test.py`.
- [x] Verify saved Player 1 keyboard / Player 2 PowerA assignment JSON on PC.
- [x] Resolve Git pull conflict caused by tracked/untracked diagnostic logs; Pi update utility works again.
- [x] Identify Windows Switch 2 USB audio-device switch; changing Windows sound output restores audio.

### Current work: controller configuration
- [x] Prototype sequential button-binding wizard and document its shortcomings.
- [ ] Test `controller_setup_v2.py` selective action editor on PC and Pi; this is a prototype, not yet production-ready.
- [ ] Complete end-to-end application of remapped axes, D-pad hats/buttons, and triggers in `input_manager.py`.
- [ ] Provide a clear live preview, duplicate-binding warnings, cancellation without saving, and reset-to-default.
- [ ] Ensure controller list refreshes after reconnect and doesn't display stale device names.
- [ ] Verify save/load of overrides after restart and after a Pi Git update.
- [ ] Improve persistent player assignment for two identical GUID devices; do not persist ephemeral instance IDs.
- [ ] Verify PowerA Windows trigger idle/pressed polarity and conflicting Switch 2 `C`/`L` reading.
- [ ] Add screenshot and extra/back buttons where available, without stealing OS/Steam shortcuts.

### Device support gaps
- [ ] Original Switch Pro: Windows USB/Bluetooth connection not detected.
- [ ] Switch 2 Pro: Pi enumerates device but emits no input events; investigate OS driver/transport, not just mapping.
- [ ] Validate hotplugging and all remapped actions on both platforms.

### Future architecture
- [ ] Add mouse input to common action layer, with click, motion, wheel, and focus handling.
- [ ] Support multiple keyboard layouts for local multiplayer.
- [ ] Investigate optional device-aware physical keyboard/mouse backends for independent same-key two-keyboard/two-mouse play (Linux evdev, Windows Raw Input), with Pygame fallback.
- [ ] Support player-specific keyboard, mouse, and gamepad assignments and a future local battle mode.
- [ ] Audit direct `pygame.joystick.Joystick(0)` calls and held-direction polling outside the manager.
- [ ] Inspect root KobeConsole input manager and Pi update utility before sharing code.
- [ ] Preserve `games/project3` as independently runnable; share versioned reusable code without parent imports.
- [ ] Consider standalone controller-setup app in KobeConsole's games menu.

### Git safety
- [x] Stop tracking and ignore `controller_diagnostic_log.txt`; Pi pulls confirmed working.
- [ ] Verify `.gitignore` covers `controller_settings.json` and any temporary settings files at both launcher and game locations.
- [ ] Track source code and default profiles, never machine-local overrides.
- [ ] Validate Git update utility with per-device settings on both machines.

## Priority 2: KobeConsole launcher
- [ ] Display at least seven game icons side-by-side or as many as fit cleanly.
- [ ] Add horizontal scrolling and clear selection highlight.
- [ ] Support held keyboard/controller navigation and test both display sizes.

## Priority 3: Reliability and playtesting

### Battle mechanics
- [ ] Verify same-turn stat boosts/drops, including Attack, Defense, special stats, Accuracy and Evasion. Shared simulated stage update/damage path code-reviewed, not playtested.
- [ ] Verify same-turn Burn physical-damage penalty; confirm simulated-status copy correction is actually installed.
- [ ] Verify same-turn Sleep, Freeze, Paralysis and critical-hit stage interactions.
- [ ] Verify poison/bad-poison/burn residual timing and fainting.
- [ ] Confirm authoritative multiplayer results and synchronized event playback.

### Multiplayer
- [ ] Retest lead confirmation lock without preventing cursor navigation or Pokémon inspection.
- [ ] Retest forced-switch waiting/deadlock and audit packet consumers.
- [ ] Audit LAN rematches when one player finishes results before the other.
- [ ] Test rematch/rematch, rematch/quit, quit/quit, disconnect and stale packets.

### Interface and music
- [ ] Fix invisible selection highlight in CALC > PKMN (`BATTLE_CALCULATOR_SELECT`), verify both sides.
- [ ] Expand hold-to-scroll where useful.
- [ ] Monitor intermittent RBY Rocket Hideout and GSC Lab silence; tracks themselves appeared healthy.
- [ ] Verify shuffle playback advances at song end and handles load/play failures.

## Priority 4: Existing single-player polish

### Trainer Battle
- [x] Random Trainer and scrollable trainer browser exist.
- [ ] Complete varied, balanced teams for 162 trainers, preserving recognizable characters.
- [ ] Exclude trainer Pokémon without an implemented damaging move; verify learnset legality.
- [ ] Improve coverage, EVs, natures and elite trainer challenge; validate roster before release.

### Tournament / Defend Gym / Endless
- [x] Tournament exists; [ ] consider difficulty/championship variants.
- [ ] Improve three challengers per gym across 18 gyms and diversify matchups.
- [x] Endless carries HP/status between wins, heals new runs, and restricts mid-run team changes.
- [ ] Add personal-best streak and milestone opponents.

### Saves
- [x] Revision 24 generated 19 highest-BST default teams (overall plus 18 types), user tested.
- [x] Reset preserves teams and music, user confirmed.
- [ ] Check save compatibility as new modes/settings are introduced.

## Priority 5: New single-player modes
- [ ] **Rental Challenge:** Rental pool, team assembly, consecutive opponents, optional swaps, streak records.
- [ ] **Boss Rush:** Gym Leaders, Elite Four, Champions, custom elites, superboss, records.
- [ ] **Type Gauntlet:** Choose one of 18 types, restricted team, challenging matchups, type records.
- [ ] **Legendary Showdown:** Legendary-themed opponents, escalation and completion records.

## Priority 6: Expand move functionality
- [ ] Implement missing damaging, status, stat-stage, and secondary-effect moves.
- [ ] Add weather, screens and timed field conditions.
- [ ] Generate canonical latest-generation level-up learnsets filtered to implemented moves; document unimplemented canonical moves.
- [ ] Refresh trainer movesets as move support grows.
- [ ] Keep enemy AI behavior documentation current and multiplayer random outcomes host-authoritative.

## Long-term vision: Full Pokémon fangame
- [ ] **Overworld:** Tile maps, movement, collision, buildings, animation and transitions.
- [ ] **NPCs:** Dialogue, choices, movement, trainer sightlines and battles.
- [ ] **Wild Pokémon:** Encounters, capture, Poké Balls, party/storage, EXP and levels.
- [ ] **RPG:** Routes/towns, Centers, shops, inventory, Gyms, badges, quests and story.
- [ ] **Integration:** Reuse battle engine, trainer data, HP/status/EXP and save system while keeping standalone simulator mode.

## Progress log
| Milestone | Status | Evidence |
| --- | --- | --- |
| Revision 24 | Completed | 19 teams generated; save reset preserves teams; user committed/tested |
| Controller raw mapping | Completed | Nine Windows/Pi trials documented |
| Controller profiles and disconnect handling | Tested on PC and Pi | PowerA, Switch 1 Pi, Switch 2 PC; hotplug PC |
| Two-player input separation | Tested on PC and Pi | `local_input_test.py` |
| Persistent player assignment | Partial | PC JSON verified; full gameplay persistence not yet validated |
| Controller remapping | In progress | First wizard exposed axis/hat and device-selection shortcomings |
| Git log conflict | Resolved | User confirmed Pi updater working |

## Next focused task
1. Run `controller_setup_v2.py` as a **standalone prototype**, preserving the current working `input_manager.py`.
2. Validate single-action selection, controller switching, reset/discard, and saving on PC before Pi.
3. Integrate any confirmed new axis/hat override formats into `input_manager.py` before claiming gameplay remapping works.
4. Continue with optional physical keyboard/mouse device enumeration and player assignment after controller editor is reliable.

**Rule:** Update checkboxes only after implementation and verification, and commit stable milestones.
