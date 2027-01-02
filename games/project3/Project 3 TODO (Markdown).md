# Project 3 Roadmap and TODO

Updated after the level-up metadata promotion validation (post-Revision 27).

## Current baseline

- Revision 27 was committed with evolution relationships and inherited learnsets.
- Subsequently, the trainer roster and 19 default teams were updated and committed (revision number not specified).
- The level-up metadata promotion has passed validation; a new commit and in-game smoke test have not yet been confirmed.

## Completed / verified

- [x] Verify same-turn stat boosts, drops, paralysis and sleep using integration tests.
- [x] Fix LAN lead-selection synchronization; preserve browsing after lead confirmation. Tested successfully.
- [x] Restore battle calculator Pokémon-selection highlight. Tested successfully.
- [x] Update launcher to display four panels and support up to seven visible panels. User confirmed the revision worked.
- [x] Add evolution relationships and evolution methods to the 392-species stats dataset.
- [x] Inherit implemented moves from evolutionary ancestors without modifying canonical per-species move lists; Breloom's Spore verified.
- [x] Audit attacking-move availability: 20 species have no implemented damaging move after inheritance; seven gain attacks through inheritance.
- [x] Revise trainer roster to use final-stage Pokémon with at least one assigned attacking move; user confirmed.
- [x] Revise 19 generated default teams to use final-stage Pokémon with an assigned damaging move; user confirmed.
- [x] Generate and validate level-up metadata: 392 Pokémon, 2,005 move assignments, 32 level-zero entries, four temporary noncanonical Tackle exceptions. User reports promotion passed.

## Next: protect and verify the new data baseline

- [ ] Launch Project 3 with the promoted `data/pkmn_stats.json` and verify normal startup, team loading, and a battle.
- [ ] Confirm Breloom still has inherited Spore and the 19 default teams and trainer roster remain correct after metadata promotion.
- [ ] Commit the promoted level-up metadata and any remaining intentional changes as the next revision.
- [ ] Preserve the promotion backup; archive or remove only temporary previews/reports after committing.

## Move implementation and data quality

- [ ] Prioritize implementing canonical attacking moves for the 20 currently unusable species, then rerun the availability audit.
- [ ] Update trainer and default-team generation rules when additional species become eligible; keep the at-least-one-damaging-move requirement.
- [ ] Continue the unimplemented canonical move backlog, including move effects and tests.
- [ ] Keep `moves` (current battle simulator availability) distinct from `level_up_moves` (species-specific RPG metadata).
- [ ] Define future RPG behavior for level 0 (special/evolution move), level 1 (initial/relearnable move), and `null` (temporary noncanonical move). Do not reinterpret stored source values prematurely.
- [ ] Decide how to handle Pokémon learnsets from different source version groups when the RPG is designed.
- [ ] Add data validation to future learnset regeneration so existing evolution and level metadata are not accidentally discarded.

## Battle and multiplayer follow-up

- [ ] Run an end-to-end two-device LAN rematch test when convenient, especially when players leave results screens at different times. Isolated protocol tests passed; live test deferred.
- [ ] Investigate intermittent RBY Rocket Hideout / GSC Lab silence only if it recurs; currently not reproducible and deliberately deferred.
- [ ] Continue checking controller behavior on Windows and Raspberry Pi, including devices with different input mappings and hot-plug behavior.
- [ ] Investigate the Switch 2 Pro controller on Raspberry Pi, where connection is detected but input events were not observed.
- [ ] Maintain authoritative-host turn resolution and reusable battle states across single-player, LAN and online modes.
- [ ] Keep the enemy AI explanation document synchronized with AI changes; eventually simplify the omniscient AI popup to current action probabilities from live selection data.

## Longer-term RPG groundwork

- [ ] Implement level-up move-learning and move replacement using `level_up_moves` metadata.
- [ ] Implement evolution triggering and form/region-specific conditions using the evolution data.
- [ ] Design wild encounters, overworld maps, NPC conversations, and trainer encounters.
- [ ] Keep the battle simulator's existing behavior stable while adding reusable RPG systems incrementally.

## Working rules

- Change one focused area at a time and protect known-good behavior.
- Preserve saved teams and player progress unless an explicit reset is requested.
- Validate generated JSON before promotion; back up active data and keep source provenance.
- Prefer complete drop-in function/file replacements with precise test instructions.
