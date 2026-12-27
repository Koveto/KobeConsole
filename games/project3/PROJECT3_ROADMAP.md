# Project 3 / KobeConsole Development Roadmap

**Checkpoint:** Revision 24 (user-confirmed commit; 19 default teams tested)

This is a living progress log. Update checkboxes and the changelog as work is implemented and verified. Distinguish **implemented**, **code-reviewed**, and **playtested**. A suggested fix is not a completed fix.

## Status legend
- `[x]` Completed or confirmed by Kobe.
- `[ ]` Open, not implemented, or not yet verified.
- **In progress / needs verification** means some code or investigation exists, but do not mark complete yet.

## Priority 1: Cross-platform controller compatibility

### Groundwork
- [x] Collect raw Pygame input mappings on Windows and Raspberry Pi (nine trials).
- [x] Document GUIDs, button numbers, hats, axes, and observed detection failures. See `project3_controller_test_notes.md`.
- [x] Confirm two controllers produce separate instance IDs and events on Pi (Switch 1 Pro + PowerA) and PC (Switch 2 Pro + PowerA).
- [ ] Verify conflicting Windows Switch 2 `C` and `L` readings (both recorded as button 12).
- [ ] Verify PowerA Windows trigger resting/pressed axis values.

### Device support
- [x] PowerA Core (Plus) wired: raw inputs work on Windows and Pi.
- [x] Switch 1 Pro: raw inputs work on Pi.
- [ ] Switch 1 Pro: establish USB/Bluetooth connection on Windows (currently not detected).
- [x] Switch 2 Pro: raw inputs work via USB on Windows (`If_Hid`).
- [ ] Switch 2 Pro: resolve Pi detection-without-input-events problem; may reconnect to Switch 2 console. Mapping changes alone cannot solve this.
- [ ] Test controller reconnect/disconnect while game is running.
- [ ] Confirm every device works in actual Project 3 gameplay, not just diagnostics.

### Robust input architecture
- [ ] Replace OS-wide fixed button assumptions with GUID/platform-specific controller profiles and sensible fallbacks.
- [ ] Preserve working PowerA behavior throughout migration.
- [ ] Track connected controllers by Pygame instance ID; do not treat joystick index 0 as a permanent identity.
- [ ] Store separate axis press/release state per controller.
- [ ] Normalize buttons, hats, sticks, shoulders, and triggers into game actions.
- [ ] Support multiple controllers and keyboard/controller combinations for future local two-player battles.
- [ ] Add configurable per-device button assignments and per-player device assignment.
- [ ] Save local user preferences, with defaults and a reset-to-default option.
- [ ] Support new/unrecognized controllers through an interactive mapping/setup utility (possibly a separate KobeConsole game).
- [ ] Audit direct `pygame.joystick.Joystick(0)` uses outside `input_manager.py`, including held-direction menus.
- [ ] Inspect KobeConsole root input manager and Project 3 local input manager before refactoring.
- [ ] Share reusable implementation without making the standalone `games/project3` directory depend on its parent KobeConsole directory.

### Git / Pi update safety
- [ ] Inspect existing `.gitignore` and Pi Git update utility before reorganizing or adding runtime configuration.
- [ ] Track default controller profiles and source code in Git.
- [ ] Ignore machine-local settings and generated diagnostic logs (e.g. `controller_settings.json`, `controller_diagnostic_log.txt`) at the correct repository level.
- [ ] Check whether any runtime files are already tracked; `.gitignore` does not untrack existing files.
- [ ] Verify a Pi update/pull leaves local mappings intact and does not cause conflicts.

## Priority 2: KobeConsole launcher
- [ ] Display at least seven game icons horizontally, or as many as fit cleanly.
- [ ] Scroll horizontally for libraries larger than the visible capacity.
- [ ] Keep selected game highlighted and navigation intuitive.
- [ ] Support keyboard, held directional input, and mapped controllers.
- [ ] Test on Windows and Raspberry Pi at their actual display resolutions.

## Priority 3: Reliability and playtesting fixes

### Battle mechanics
- [ ] **Final verification:** Same-turn Attack/Defense/Sp. Attack/Sp. Defense stage changes and Accuracy/Evasion.
  - Code path reviewed: shared simulated modifiers are updated immediately and copied into the next action's damage/accuracy calculation.
  - Critical hits intentionally ignore negative offensive and positive defensive stages.
  - Not yet marked playtested.
- [ ] **Final verification:** Burn inflicted by the first action reduces later Physical damage that turn.
  - A simulated-status-copy gap was identified; verify the correction is present in the current `update.py`.
- [ ] Verify same-turn Sleep, Freeze, and Paralysis, including skip-action logic and sleep counters.
- [ ] Verify poison/bad poison/burn residual timing and fainting.
- [ ] Verify host-authoritative turn results and presentation remain identical on both multiplayer clients.

### Multiplayer
- [ ] Retest LAN lead lock: confirmed lead must not change, but cursor navigation and Pokémon inspection must remain available. Confirmation guard based on `app.player_lead is not None` was recommended; check current code and test both host/joiner orders.
- [ ] Retest forced-switch deadlock where one peer waits forever after the other's replacement. A packet-discarding risk in `update_BATTLE_PRE_TURN()` was identified; verify fix and all other packet consumers.
- [ ] Audit LAN rematch when players reach results/rematch screens at different times.
- [ ] Test rematch/rematch, rematch/quit, quit/quit, disconnects, and mismatched readiness timing.
- [ ] Ensure no premature next battle or stale packets from previous battle.

### Battle interface
- [ ] Fix invisible selection highlight in `BATTLE_CALCULATOR_SELECT` when choosing a Pokémon from CALC > PKMN.
- [ ] Verify attacker and defender selection, return to calculator, and omniscient/revealed-information limits.
- [ ] Expand hold-to-scroll where beneficial without duplicating input logic.

### Music
- [ ] Monitor intermittent silence with RBY Rocket Hideout and GSC Lab (files appeared valid; issue not reproduced).
- [ ] Check whether shuffle's one-shot playback advances when tracks finish.
- [ ] Consider graceful handling of load/play failures and recovery from silence.

## Priority 4: Existing single-player polish

### Trainer Battle
- [x] Random Trainer option and dedicated trainer browser.
- [x] Browser navigation and visual layout tested/improved.
- [ ] Complete balanced, varied teams across 162 trainers while preserving established-character identities.
- [ ] Ensure all trainer Pokémon have a damaging move supported by the implemented move database.
- [ ] Improve coverage, roles, natures, EVs, and difficulty.
- [ ] Create a set of exceptionally challenging original elite trainers.
- [ ] Validate revised roster and test gameplay before replacing production JSON.

### Tournament
- [x] Tournament mode exists.
- [ ] Consider difficulty settings and championship variants.

### Defend Gym
- [ ] Audit three challengers per gym and all 18 types.
- [ ] Avoid repetitive single-type challenger sets; improve strategic variety.
- [ ] Validate matchup and difficulty progression.

### Endless Battle
- [x] Preserve HP/status/fainted state across consecutive wins; verified in playtesting.
- [x] Heal independent/new runs; preserve opponent full-heal behavior.
- [x] Prevent mid-run team changes and fainted lead selection; verified.
- [ ] Display personal-best streak clearly.
- [ ] Consider milestone opponents and escalating difficulty.

### Save / teams
- [x] Automatically generate 19 default teams when no teams exist: one highest-BST overall, plus one for each of 18 types (Revision 24, tested).
- [x] Save reset preserves existing teams and music data (Revision 24, user-confirmed).
- [ ] Continue checking saved-team and settings compatibility as new modes are added.

## Priority 5: New single-player modes (not implemented)

### Rental Challenge
- [ ] Generate a rental pool; let player assemble a team.
- [ ] Battle consecutive opponents and optionally exchange rentals after wins.
- [ ] Record streaks/completions.

### Boss Rush
- [ ] Curate escalating Gym Leader, Elite Four, Champion, and custom elite battles.
- [ ] Add final superboss and completion record.

### Type Gauntlet
- [ ] Restrict team to a chosen type (all 18 types supported).
- [ ] Create challenging type matchups and type-specific records.

### Legendary Showdown
- [ ] Build legendary-focused opponent teams and escalating challenge.
- [ ] Track wins and completions.

## Priority 6: Expand move functionality
- [ ] Implement missing damaging moves and secondary effects.
- [ ] Implement additional status and stat-stage moves.
- [ ] Add weather, screens, and other timed field effects when ready.
- [ ] Update canonical latest-generation level-up learnsets, filtered to implemented moves.
- [ ] Document canonical moves still unimplemented so data can be regenerated later.
- [ ] Rebuild trainer movesets as supported moves expand.
- [ ] Keep enemy AI algorithm documentation synchronized with every AI change.
- [ ] Ensure multiplayer host resolves random outcomes authoritatively.

## Long-term vision: Full Pokémon fangame

### Overworld
- [ ] Tile-based maps, movement, collision, animation, interiors, and map transitions.

### NPCs and trainers
- [ ] Dialogue and choices, NPC movement, trainer sightlines, and NPC-initiated battles.

### Wild encounters and collecting
- [ ] Wild encounter tables, capture mechanics, Poké Balls, party/storage, EXP and leveling.

### RPG systems
- [ ] Towns/routes, Pokémon Centers, shops, inventory, Gyms, badges, quests, and story progression.

### Integration
- [ ] Connect exploration to the existing battle engine, trainer data, and save system.
- [ ] Preserve HP/status/EXP across adventure battles.
- [ ] Keep standalone battle simulator mode independently playable.

## Progress log

| Checkpoint | Progress | Verification |
| --- | --- | --- |
| Revision 24 | 19 default teams generated and saved; existing teams preserved on reset | User tested and committed |
| Single-player survival | Endless Battle carries HP and persistent status between wins | User playtested |
| Trainer selection | Random Trainer and trainer browser with visual layout adjustments | User reported working |
| LAN/online | Both have worked in testing | Additional reliability cases remain open |
| Controller diagnostics | Nine trials across Pi and Windows; two-controller event separation confirmed | Raw Pygame diagnostic results |

## Next focused task

1. Inspect KobeConsole root `input_manager.py`, Project 3 local `input_manager.py`, `.gitignore`, and the Pi Git update utility.
2. Design a shared, standalone-friendly controller profile and device manager without modifying gameplay controls yet.
3. Implement one small change at a time, validating PowerA behavior on both platforms before expanding support.

**Rule:** Update this document when a feature is implemented, and mark `[x]` only after the relevant test or explicit confirmation. Commit stable milestones.
