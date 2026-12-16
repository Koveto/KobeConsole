# Move implementation review

Generated from the move source, active compiled move data, and canonical learnset audit. Categories are **review suggestions**, not proof mechanics are supported.

## Summary

- Source moves: 354
- Implemented: 116
- Remaining: 238

## CRITICAL_HIT (1)

- **Focus Energy** | Normal Status | 45 canonical species | +1 crit | Absol, Ariados, Bagon, Beedrill, Blaziken, Camerupt, Carvanha, Combusken, +37 more

## HEALING_AND_DRAIN (6)

- **Absorb** | Grass Special | 34 canonical species | drain 50% | Ariados, Beautifly, Bellossom, Breloom, Cacnea, Cacturne, Crobat, Exeggcute, +26 more
- **Giga Drain** | Grass Special | 28 canonical species | drain 50% | Bayleef, Beautifly, Bellossom, Chikorita, Cradily, Exeggcute, Exeggutor, Gloom, +20 more
- **Mega Drain** | Grass Special | 25 canonical species | drain 50% | Beautifly, Bellossom, Breloom, Cradily, Exeggcute, Exeggutor, Gloom, Grovyle, +17 more
- **Dream Eater** | Psychic Special | 8 canonical species | only on sleeping pkmn. drain 50% | Gardevoir, Gastly, Gengar, Haunter, Hoothoot, Kirlia, Noctowl, Ralts
- **Leech Life** | Bug Physical | 7 canonical species | drain 50% | Crobat, Golbat, Kabuto, Kabutops, Venomoth, Venonat, Zubat
- **Present** | Normal Physical | 1 canonical species | randomly do damage 40-120 power or heal target 25% | Deliberd

## MULTIPLE_MECHANICS (11)

- **Wrap** | Normal Physical | 21 canonical species | prevents flee. inflicts damage 2-5 turns | Arbok, Bellsprout, Chimecho, Cradily, Deoxys, DeoxysAtk, DeoxysDef, DeoxysSpd, +13 more
- **Whirlpool** | Water Special | 9 canonical species | prevents flee. inflicts damage 2-5 turns | Clamperl, Cloyster, Gorebyss, Gyarados, Huntail, Kingdra, Shellder, Wailmer, +1 more
- **Bind** | Normal Physical | 8 canonical species | prevents flee. inflicts damage 2-5 turns | Dusclops, Kecleon, Omanyte, Omastar, Onix, Pinsir, Steelix, Tangela
- **Sand Tomb** | Ground Physical | 7 canonical species | prevents flee. inflicts damage 2-5 turns | Dugtrio, Flygon, Onix, Sandslash, Steelix, Trapinch, Vibrava
- **Fire Spin** | Fire Special | 6 canonical species | prevents flee. inflicts damage 2-5 turns | Charizard, Charmander, Flareon, Ponyta, Rapidash, Vulpix
- **Sky Attack** | Flying Physical | 5 canonical species | charge turn. 30% flinch | Altaria, Ho-Oh, Lugia, Moltres, Noctowl
- **Blaze Kick** | Fire Physical | 3 canonical species | high crit and 10% burn | Blaziken, Combusken, Hitmonlee
- **Poison Tail** | Poison Physical | 2 canonical species | high crit and 10% poison | Gligar, Seviper
- **Clamp** | Water Physical | 1 canonical species | prevents flee. inflicts damage 2-5 turns | Clamperl
- **Twineedle** | Bug Physical | 1 canonical species | 2x. 20% poison | Beedrill
- **Skull Bash** | Normal Physical | 0 canonical species | +1 defense. charge turn

## MULTI_HIT (4)

- **Double Kick** | Fighting Physical | 10 canonical species | 2x | Blaziken, Combusken, Hitmonlee, Jolteon, Nidoking, Nidoqueen, NidoranF, NidoranM, +2 more
- **Beat Up** | Dark Physical | 3 canonical species | hit once for every conscious pokemon owned by target | Houndoom, Houndour, Sneasel
- **Bonemerang** | Ground Physical | 2 canonical species | 2x | Cubone, Marowak
- **Triple Kick** | Fighting Physical | 1 canonical species | x3: 10 then 20 then 30 | Hitmontop

## MULTI_TURN (16)

- **Hyper Beam** | Normal Special | 22 canonical species | recharge | Aerodactyl, Claydol, Deoxys, DeoxysAtk, Dragonair, Dragonite, Dratini, Exploud, +14 more
- **Future Sight** | Psychic Special | 21 canonical species | hit target two turns later | Absol, Alakazam, Barboach, Celebi, Drowzee, Dusclops, Duskull, Espeon, +13 more
- **Yawn** | Normal Status | 21 canonical species | target sleeps at end of next turn | Camerupt, Chimecho, Dunsparce, Gulpin, Kingdra, Magcargo, Mightyena, Poochyena, +13 more
- **Thrash** | Normal Physical | 20 canonical species | repeat 2-3 turns then confuse user | Croconaw, Cubone, Dodrio, Doduo, Feraligatr, Gyarados, Heracross, Larvitar, +12 more
- **Encore** | Normal Status | 18 canonical species | target repeat last used move 2-6 turns | Clefairy, Cleffa, Dewgong, Gulpin, Illumise, Minun, Mr. Mime, Plusle, +10 more
- **Uproar** | Normal Special | 15 canonical species | repeat several turns, can't fall asleep | Chimecho, Dodrio, Doduo, Exeggcute, Exeggutor, Exploud, Flygon, Hoothoot, +7 more
- **Solar Beam** | Grass Special | 13 canonical species | charge turn | Bayleef, Bulbasaur, Chikorita, Exeggcute, Exeggutor, Groudon, Ivysaur, Meganium, +5 more
- **Outrage** | Dragon Physical | 11 canonical species | repeat 2-3 turns then confuse user | Bagon, Dragonair, Dragonite, Dratini, Granbull, Kangaskhan, Mankey, Primeape, +3 more
- **Wish** | Normal Status | 9 canonical species | 50% healing next turn | Gardevoir, Illumise, Jirachi, Latias, Luvdisc, Natu, Togepi, Togetic, +1 more
- **Petal Dance** | Grass Special | 8 canonical species | repeat 2-3 turns then confuse user | Bellossom, Gloom, Meganium, Oddish, Roselia, Sunflora, Venusaur, Vileplume
- **Doom Desire** | Steel Special | 1 canonical species | hit target two turns later | Jirachi
- **Bide** | Normal Physical | 0 canonical species | +1 priority wait two turns, deal double damage received
- **Blast Burn** | Fire Special | 0 canonical species | recharge
- **Frenzy Plant** | Grass Special | 0 canonical species | recharge
- **Hydro Cannon** | Water Special | 0 canonical species | recharge
- **Razor Wind** | Normal Special | 0 canonical species | charge turn

## OTHER_COMPLEX (37)

- **Double-Edge** | Normal Physical | 61 canonical species | 33% recoil | Aggron, Aron, Azumarill, Bagon, Blissey, Chansey, Chimecho, Cubone, +53 more
- **Bite** | Dark Physical | 58 canonical species | 30% flinch | Aerodactyl, Arbok, Arcanine, Bagon, Blastoise, Carvanha, Crobat, Croconaw, +50 more
- **Take Down** | Normal Physical | 55 canonical species | 25% recoil | Aerodactyl, Aggron, Altaria, Ampharos, Arcanine, Aron, Blissey, Bulbasaur, +47 more
- **Protect** | Normal Status | 33 canonical species | +4 priority protect | Aggron, Anorith, Armaldo, Aron, Blastoise, Cloyster, Corphish, Crawdaunt, +25 more
- **Headbutt** | Normal Physical | 32 canonical species | 30% flinch | Aggron, Aron, Bagon, Breloom, Castform, CastformH, CastformRain, CastformSun, +24 more
- **Astonish** | Ghost Physical | 31 canonical species | 30% flinch | Aipom, Chimecho, Cradily, Crobat, Diglett, Dugtrio, Dusclops, Duskull, +23 more
- **Safeguard** | Normal Status | 27 canonical species | protect user field from ailment and confusion five turns | Altaria, Bayleef, Butterfree, Chikorita, Chimecho, Dewgong, Dragonair, Dragonite, +19 more
- **Knock Off** | Dark Physical | 21 canonical species | target drops item | Absol, Banette, Bellsprout, Corphish, Crawdaunt, Deoxys, DeoxysDef, DeoxysSpd, +13 more
- **Rock Slide** | Rock Physical | 21 canonical species | 30% flinch | Aerodactyl, Aggron, Aron, Camerupt, Lairon, Larvitar, Lunatone, Magcargo, +13 more
- **Stomp** | Normal Physical | 20 canonical species | 30% flinch | Entei, Exeggutor, Exploud, Girafarig, Kangaskhan, Kingler, Krabby, Lickitung, +12 more
- **Detect** | Fighting Status | 17 canonical species | +4 priority protect | Absol, Blaziken, Combusken, Grovyle, Hariyama, Hitmonchan, Hitmontop, Makuhita, +9 more
- **Fake Out** | Normal Physical | 15 canonical species | +3 priority. can only be used first turn user in battle. flinch | Delcatty, Hariyama, Hitmonchan, Hitmonlee, Hitmontop, Kangaskhan, Lombre, Ludicolo, +7 more
- **Extrasensory** | Psychic Special | 14 canonical species | 10% flinch | Baltoy, Chimecho, Claydol, Entei, Exeggcute, Exeggutor, Ho-Oh, Hoothoot, +6 more
- **Counter** | Fighting Physical | 13 canonical species | -5 priority counter double physical damage | Breloom, DeoxysDef, Heracross, Hitmonchan, Hitmontop, Medicham, Meditite, Slaking, +5 more
- **Psych Up** | Normal Status | 13 canonical species | copy target stat change | Drowzee, Espeon, Golduck, Grumpig, Hypno, Medicham, Meditite, Psyduck, +5 more
- **Twister** | Dragon Special | 12 canonical species | 20% flinch | Dragonair, Dragonite, Dratini, Gyarados, Horsea, Kingdra, Milotic, Pidgeot, +4 more
- **Destiny Bond** | Ghost Status | 10 canonical species | if user faint this turn, OHKO | Cacnea, Cacturne, Gastly, Gengar, Haunter, Koffing, Qwilfish, Weezing, +2 more
- **Snore** | Normal Special | 10 canonical species | only if asleep. 30% flinch | Barboach, Grumpig, Sealeo, Snorlax, Spheal, Spoink, Teddiursa, Ursaring, +2 more
- **Sheer Cold** | Ice Special | 8 canonical species | OHKO | Articuno, Dewgong, Glalie, Kyogre, Lapras, Sealeo, Spheal, Walrein
- **Fissure** | Ground Physical | 7 canonical species | OHKO | Barboach, Camerupt, Diglett, Dugtrio, Groudon, Trapinch, Whiscash
- **Mirror Coat** | Psychic Special | 7 canonical species | -5 priority counter double special damage | Corsola, DeoxysDef, Electrode, Suicune, Voltorb, Wobbuffet, Wynaut
- **Role Play** | Psychic Status | 6 canonical species | copy target ability | Alakazam, Banette, Kadabra, Mr. Mime, Shuppet, Stantler
- **Guillotine** | Normal Physical | 5 canonical species | OHKO | Corphish, Crawdaunt, Kingler, Krabby, Pinsir
- **Horn Drill** | Normal Physical | 4 canonical species | OHKO | Goldeen, Rhydon, Rhyhorn, Seaking
- **Mimic** | Normal Status | 4 canonical species | copy target last move | Jigglypuff, Mr. Mime, Sudowoodo, Wigglytuff
- **Recycle** | Normal Status | 4 canonical species | recycle item | Mr. Mime, Porygon, Porygon2, Snorlax
- **High Jump Kick** | Fighting Physical | 3 canonical species | if miss, 50% recoil | Hitmonlee, Medicham, Meditite
- **Waterfall** | Water Physical | 3 canonical species | 20% flinch | Goldeen, Gyarados, Seaking
- **Hyper Fang** | Normal Physical | 2 canonical species | 10% flinch | Raticate, Rattata
- **Thief** | Dark Physical | 2 canonical species | thief item | Kecleon, Mightyena
- **Submission** | Fighting Physical | 1 canonical species | 25% recoil | Pinsir
- **Bone Club** | Ground Physical | 0 canonical species | 10% flinch
- **Jump Kick** | Fighting Physical | 0 canonical species | if miss, 50% recoil
- **Needle Arm** | Grass Physical | 0 canonical species | 30% flinch
- **Rolling Kick** | Fighting Physical | 0 canonical species | 30% flinch
- **Struggle** | Normal Physical | 0 canonical species | 25% remaining hp recoil
- **Volt Tackle** | Electric Physical | 0 canonical species | 33% recoil and 10% paralyze

## REVIEW_UNCLASSIFIED (108)

- **Confusion** | Psychic Special | 43 canonical species | 10% confuse | Alakazam, Baltoy, Butterfree, Celebi, Chimecho, Claydol, Drowzee, Dustox, +35 more
- **Water Pulse** | Water Special | 35 canonical species | 20% confuse | Barboach, Blastoise, Goldeen, Golduck, Gorebyss, Horsea, Huntail, Kingdra, +27 more
- **Helping Hand** | Normal Status | 33 canonical species | +5 priority, boost ally 50% power | Arcanine, Azumarill, Azurill, Blissey, Chansey, Eevee, Espeon, Flareon, +25 more
- **Supersonic** | Normal Status | 31 canonical species | 100% confuse | Aerodactyl, Butterfree, Chinchou, Cloyster, Crobat, Exploud, Flygon, Golbat, +23 more
- **Confuse Ray** | Ghost Status | 30 canonical species | 100% confuse | Ampharos, Chinchou, Cradily, Crobat, Dusclops, Duskull, Flaaffy, Gastly, +22 more
- **Psybeam** | Psychic Special | 30 canonical species | 10% confuse | Alakazam, Baltoy, Butterfree, Claydol, Drowzee, Dustox, Espeon, Gardevoir, +22 more
- **Rest** | Psychic Status | 30 canonical species | 100% healing, falls asleep | Barboach, Dewgong, Exploud, Furret, Groudon, Grumpig, Jigglypuff, Jirachi, +22 more
- **Flail** | Normal Physical | 29 canonical species | less hp, more power. max 200 power | Chinchou, Corsola, Croconaw, Dunsparce, Feebas, Feraligatr, Goldeen, Gyarados, +21 more
- **Fury Swipes** | Normal Physical | 27 canonical species | 2-5x | Aipom, Ariados, Furret, Golduck, Kecleon, Linoone, Lombre, Mankey, +19 more
- **Rollout** | Rock Physical | 26 canonical species | five turns doubling power every time | Azumarill, Cyndaquil, Donphan, Dunsparce, Electrode, Forretress, Geodude, Graveler, +18 more
- **Earthquake** | Ground Physical | 25 canonical species | hits dig | Barboach, Camerupt, Diglett, Donphan, Dugtrio, Flygon, Geodude, Golem, +17 more
- **Light Screen** | Psychic Status | 23 canonical species | reduce special damage 50% 5 turns | Ampharos, Bayleef, Blissey, Chansey, Chikorita, Dustox, Electabuzz, Electrode, +15 more
- **Disable** | Normal Status | 22 canonical species | disable 1-8 turns | Alakazam, Drowzee, Dusclops, Duskull, Golduck, Grimer, Hypno, Igglybuff, +14 more
- **Covet** | Normal Status | 21 canonical species | take target turn | Blissey, Chansey, Eevee, Espeon, Flareon, Jigglypuff, Jolteon, Jynx, +13 more
- **Leech Seed** | Grass Status | 21 canonical species | seeds | Bayleef, Breloom, Bulbasaur, Cacnea, Cacturne, Celebi, Chikorita, Cradily, +13 more
- **Recover** | Normal Status | 21 canonical species | 50% healing | Alakazam, Celebi, Corsola, Deoxys, DeoxysDef, DeoxysSpd, Ho-Oh, Kadabra, +13 more
- **Explosion** | Normal Physical | 18 canonical species | user faints | Baltoy, Claydol, Electrode, Forretress, Geodude, Golem, Graveler, Koffing, +10 more
- **Mist** | Ice Status | 18 canonical species | prevent user stat changes | Altaria, Articuno, Lapras, Lombre, Lotad, Lugia, Mewtwo, Pelipper, +10 more
- **Night Shade** | Ghost Special | 17 canonical species | user level damage | Ariados, Banette, Deoxys, DeoxysAtk, DeoxysDef, DeoxysSpd, Dusclops, Duskull, +9 more
- **Splash** | Normal Status | 16 canonical species | does nothing | Azurill, Clefairy, Cleffa, Feebas, Grumpig, Gyarados, Hoppip, Jumpluff, +8 more
- **Bounce** | Flying Physical | 15 canonical species | bounce turn | Azumarill, Azurill, Blaziken, Combusken, Grumpig, Hoppip, Jumpluff, Mantine, +7 more
- **Surf** | Water Special | 15 canonical species | hits dive | Milotic, Mudkip, Omanyte, Omastar, Sealeo, Slowbro, Slowking, Slowpoke, +7 more
- **Sweet Kiss** | Fairy Status | 15 canonical species | 100% confuse | Blissey, Chansey, Clefairy, Cleffa, Igglybuff, Jigglypuff, Jynx, Luvdisc, +7 more
- **Gust** | Flying Special | 14 canonical species | hits flying | Articuno, Beautifly, Butterfree, Dustox, Ho-Oh, Lugia, Masquerain, Moltres, +6 more
- **Haze** | Ice Status | 14 canonical species | reset all stat | Arbok, Articuno, Crobat, Ekans, Golbat, Koffing, Murkrow, Quagsire, +6 more
- **Rapid Spin** | Normal Physical | 14 canonical species | clear hazard and binding and seed | Baltoy, Blastoise, Claydol, Donphan, Forretress, Hitmontop, Pineco, Sandshrew, +6 more
- **Reflect** | Psychic Status | 14 canonical species | reduce physical damage 50% 5 turns | Alakazam, Articuno, Bayleef, Chikorita, Exeggcute, Exeggutor, Hoothoot, Kadabra, +6 more
- **Sunny Day** | Fire Status | 14 canonical species | sun | Castform, CastformH, CastformRain, CastformSun, Entei, Ho-Oh, Magby, Magmar, +6 more
- **Endure** | Normal Status | 13 canonical species | +4 priority. prevents hp from lowering below 1 this turn | Corsola, Hariyama, Heracross, Hitmonlee, Kangaskhan, Makuhita, Medicham, Meditite, +5 more
- **Fury Attack** | Normal Physical | 13 canonical species | 2-5x | Altaria, Beedrill, Dodrio, Doduo, Donphan, Fearow, Heracross, Nidoking, +5 more
- **Reversal** | Fighting Physical | 13 canonical species | less hp, more power. max 200 power | Arcanine, Blaziken, Combusken, Growlithe, Hariyama, Hitmonlee, Kangaskhan, Makuhita, +5 more
- **Stockpile** | Normal Status | 13 canonical species | store energy | Arbok, Cradily, Ekans, Gulpin, Jigglypuff, Lantern, Lileep, Mawile, +5 more
- **Dig** | Ground Physical | 12 canonical species | dig turn | Diglett, Dugtrio, Hitmontop, Nincada, Ninjask, Onix, Sandshrew, Sandslash, +4 more
- **Fury Cutter** | Bug Physical | 12 canonical species | power doubles if used in succession, max five turns | Anorith, Armaldo, Farfetchd, Gligar, Ninjask, Paras, Parasect, Sandshrew, +4 more
- **Spit Up** | Normal Special | 12 canonical species | power is 100 times energy | Arbok, Cradily, Ekans, Gulpin, Jigglypuff, Lantern, Lileep, Mawile, +4 more
- **Superpower** | Fighting Physical | 12 canonical species | -1 user attack -1 user defense | Azumarill, Croconaw, DeoxysAtk, Feraligatr, Marill, Nidoqueen, Pinsir, Regice, +4 more
- **Swallow** | Normal Status | 12 canonical species | heals 25% one energy, 50% two, 100% three | Arbok, Cradily, Ekans, Gulpin, Jigglypuff, Lantern, Lileep, Mawile, +4 more
- **Taunt** | Dark Status | 12 canonical species | target only use damaging moves | Absol, Corphish, Crawdaunt, DeoxysAtk, Mawile, Meowth, Mightyena, Murkrow, +4 more
- **Bullet Seed** | Grass Physical | 11 canonical species | 2-5x | Cacnea, Cacturne, Exeggcute, Exeggutor, Hoppip, Jumpluff, Mantine, Octillery, +3 more
- **Low Kick** | Fighting Physical | 11 canonical species | more damage the heavier, max 120 power | Electabuzz, Elekid, Hitmonlee, Machamp, Machoke, Machop, Magby, Magmar, +3 more
- **Rock Blast** | Rock Physical | 11 canonical species | 2-5x | Anorith, Armaldo, Geodude, Golem, Graveler, Nosepass, Octillery, Omanyte, +3 more
- **Self-Destruct** | Normal Physical | 11 canonical species | user faints | Baltoy, Claydol, Electrode, Forretress, Geodude, Golem, Graveler, Koffing, +3 more
- **Lock-On** | Normal Status | 10 canonical species | next move hits | Magnemite, Magneton, Nosepass, Octillery, Porygon, Porygon2, Regice, Regirock, +2 more
- **Pin Missile** | Bug Physical | 10 canonical species | 2-5x | Ariados, Beedrill, Cacnea, Cacturne, Heracross, Jolteon, Linoone, Qwilfish, +2 more
- **Belly Drum** | Normal Status | 9 canonical species | halve user hp, max attack | Hariyama, Lickitung, Linoone, Makuhita, Politoed, Poliwag, Poliwhirl, Snorlax, +1 more
- **Perish Song** | Normal Status | 9 canonical species | perish song | Absol, Altaria, Celebi, Gengar, Jynx, Lapras, Misdreavus, Smoochum, +1 more
- **Seismic Toss** | Fighting Physical | 8 canonical species | user level damage | Hariyama, Machamp, Machoke, Machop, Makuhita, Mankey, Pinsir, Primeape
- **Spikes** | Ground Status | 8 canonical species | spike | Cacnea, Cacturne, Cloyster, DeoxysDef, Forretress, Pineco, Qwilfish, Skarmory
- **Dive** | Water Physical | 7 canonical species | dive turn | Dewgong, Gorebyss, Huntail, Relicanth, Seel, Wailmer, Wailord
- **Eruption** | Fire Special | 7 canonical species | more user remaining hp, more power. up to 150 | Camerupt, Cyndaquil, Entei, Groudon, Quilava, Torkoal, Typhlosion
- **Hail** | Ice Status | 7 canonical species | hailstorm | Castform, CastformH, CastformRain, CastformSun, Sealeo, Spheal, Walrein
- **Spite** | Ghost Status | 7 canonical species | target last move reduce 4 PP | Banette, Gastly, Gengar, Haunter, Shedinja, Shuppet, Vulpix
- **Metronome** | Normal Status | 6 canonical species | use random move | Clefable, Clefairy, Mew, Snorlax, Togepi, Togetic
- **Attract** | Normal Status | 5 canonical species | infatuation | Beautifly, Delcatty, Luvdisc, Milotic, Skitty
- **Dynamic Punch** | Fighting Physical | 5 canonical species | 100% confuse | Breloom, Machamp, Machoke, Machop, Poliwrath
- **Focus Punch** | Fighting Physical | 5 canonical species | -3 priority. if use takes damage, cancel attack | Breloom, Hariyama, Hitmonchan, Makuhita, Vigoroth
- **Follow Me** | Normal Status | 5 canonical species | +2 priority. redirects damage | Clefairy, Furret, Sentret, Togepi, Togetic
- **Imprison** | Psychic Status | 5 canonical species | prevent target from using moves that both target and user learned | Baltoy, Claydol, Mew, Stantler, Vulpix
- **Mirror Move** | Flying Status | 5 canonical species | use target last used move | Fearow, Pidgeot, Pidgeotto, Pidgey, Spearow
- **Slack Off** | Normal Status | 5 canonical species | 50% healing | Slaking, Slakoth, Slowbro, Slowking, Slowpoke
- **Heal Bell** | Normal Status | 4 canonical species | cure party status | Celebi, Chimecho, Miltank, Skitty
- **Skill Swap** | Psychic Status | 4 canonical species | swap abilities | Deoxys, DeoxysAtk, DeoxysDef, DeoxysSpd
- **Sleep Talk** | Normal Status | 4 canonical species | only if asleep. use random other learned move | Exploud, Loudred, Snorlax, Whismur
- **Teeter Dance** | Normal Status | 4 canonical species | 100% confuse | Grumpig, Lombre, Mr. Mime, Spinda
- **Torment** | Dark Status | 4 canonical species | prevent using same move twice in a row | Houndoom, Houndour, Murkrow, Nuzleaf
- **Arm Thrust** | Fighting Physical | 3 canonical species | 2-5x | Hariyama, Heracross, Makuhita
- **Aromatherapy** | Grass Status | 3 canonical species | cure party status | Paras, Parasect, Roselia
- **Brick Break** | Fighting Physical | 3 canonical species | breaks screens | Breloom, Heracross, Hitmonlee
- **Mind Reader** | Normal Status | 3 canonical species | next move hits | Nincada, Ninjask, Shedinja
- **Revenge** | Fighting Physical | 3 canonical species | -4 priority, 120 power if damaged this turn | Machamp, Machoke, Machop
- **Water Spout** | Water Special | 3 canonical species | more user remaining hp, more power. up to 150 | Kyogre, Wailmer, Wailord
- **Bone Rush** | Ground Physical | 2 canonical species | 2-5x | Cubone, Marowak
- **Comet Punch** | Normal Physical | 2 canonical species | 2-5x | Ledian, Ledyba
- **Conversion** | Normal Status | 2 canonical species | change type to random user move type | Porygon, Porygon2
- **Conversion 2** | Normal Status | 2 canonical species | change type to random type resist or immune to previous move used against it | Porygon, Porygon2
- **Double Slap** | Normal Physical | 2 canonical species | 2-5x | Delcatty, Skitty
- **Fly** | Flying Physical | 2 canonical species | fly turn | Rayquaza, Salamence
- **Pain Split** | Normal Status | 2 canonical species | set user and target hp to average of their current hp | Gulpin, Misdreavus
- **Pay Day** | Normal Physical | 2 canonical species | money | Meowth, Persian
- **Soft-Boiled** | Normal Status | 2 canonical species | 50% healing | Blissey, Chansey
- **Super Fang** | Normal Physical | 2 canonical species | damage equal to half target remaining hp | Raticate, Rattata
- **Trick** | Psychic Status | 2 canonical species | swap items | Banette, Shuppet
- **Assist** | Normal Status | 1 canonical species | randomly use target trainer's move | Skitty
- **Dizzy Punch** | Normal Physical | 1 canonical species | 20% confuse | Spinda
- **Foresight** | Normal Status | 1 canonical species | normal/fighting hit ghost | Skitty
- **Grudge** | Ghost Status | 1 canonical species | if user faint this turn, target move PP to 0 | Shedinja
- **Icicle Spear** | Ice Physical | 1 canonical species | 2-5x | Cloyster
- **Milk Drink** | Normal Status | 1 canonical species | 50% healing | Miltank
- **Substitute** | Normal Status | 1 canonical species | 25% sub | Kecleon
- **Water Sport** | Water Status | 1 canonical species | halve fire type damage | Gorebyss
- **Barrage** | Normal Physical | 0 canonical species | 2-5x
- **Dragon Rage** | Dragon Special | 0 canonical species | 40 damage
- **Facade** | Normal Physical | 0 canonical species | 140 power if user burned paralyzed or poisoned
- **Frustration** | Normal Physical | 0 canonical species | less happiness more power up to 102
- **Ice Ball** | Ice Physical | 0 canonical species | power doubles if used in succession, max five turns
- **Magic Coat** | Psychic Status | 0 canonical species | +4 priority reflect move used on user
- **Magnitude** | Ground Physical | 0 canonical species | random power 10-150
- **Mud Sport** | Ground Status | 0 canonical species | halve electric type damage
- **Nightmare** | Ghost Status | 0 canonical species | only on sleeping pkmn. deal 50%
- **Odor Sleuth** | Normal Status | 0 canonical species | ignore evastion, normal/fighting hit ghost
- **Psywave** | Psychic Special | 0 canonical species | inflicts damage between 50% and 150% of user's level
- **Return** | Normal Physical | 0 canonical species | more happiness more power up to 102
- **Signal Beam** | Bug Special | 0 canonical species | 10% confuse
- **Sky Uppercut** | Fighting Physical | 0 canonical species | hits bounce and fly
- **Smelling Salts** | Normal Physical | 0 canonical species | if user paralyzed, 140 power and cure paralysis
- **Snatch** | Dark Status | 0 canonical species | +4 priority steals targets move
- **Sonic Boom** | Normal Special | 0 canonical species | 20 damage
- **Spike Cannon** | Normal Physical | 0 canonical species | 2-5x

## SPECIALIZED (4)

- **Teleport** | Psychic Status | 12 canonical species | -6 priority. switches out. ends wild battle | Abra, Alakazam, Claydol, Deoxys, DeoxysAtk, DeoxysDef, Gardevoir, Kadabra, +4 more
- **Transform** | Normal Status | 2 canonical species | transforms | Ditto, Mew
- **Hidden Power** | Normal Special | 1 canonical species | power and type depend on IV | Unown
- **Sketch** | Normal Status | 1 canonical species | learn move | Smeargle

## STATUS_CONDITION (2)

- **Tri Attack** | Normal Special | 5 canonical species | 20% burn freeze or paralyze | Dodrio, Dugtrio, Magneton, Porygon, Porygon2
- **Refresh** | Normal Status | 0 canonical species | cure burn paralysis poison

## STAT_STAGE (32)

- **Crunch** | Dark Physical | 46 canonical species | 20% -1 defense | Aerodactyl, Arbok, Arcanine, Bagon, Carvanha, Corphish, Crawdaunt, Croconaw, +38 more
- **Ancient Power** | Rock Special | 36 canonical species | 10% +1 all stat | Aerodactyl, Anorith, Armaldo, Articuno, Baltoy, Celebi, Claydol, Corsola, +28 more
- **Curse** | Ghost Status | 20 canonical species | ghost-type pkmn lose 50% hp, then deal damage every turn. non-ghost +1 attack +1 defense -1 speed | Banette, Camerupt, Dusclops, Duskull, Forretress, Gastly, Gengar, Haunter, +12 more
- **Endeavor** | Normal Physical | 20 canonical species | lower target hp to user hp | Beedrill, Corphish, Crawdaunt, Cubone, Dodrio, Doduo, Dunsparce, Grovyle, +12 more
- **Mud-Slap** | Ground Special | 19 canonical species | -1 accuracy | Baltoy, Barboach, Claydol, Cubone, Diglett, Dugtrio, Dunsparce, Flygon, +11 more
- **Metal Claw** | Steel Physical | 17 canonical species | 10% +1 attack | Aggron, Anorith, Armaldo, Aron, Kingler, Krabby, Lairon, Metagross, +9 more
- **Swagger** | Normal Status | 16 canonical species | target +2 attack but confuse | Carvanha, Drowzee, Entei, Hypno, Mankey, Mightyena, Nuzleaf, Poochyena, +8 more
- **Charge** | Electric Status | 15 canonical species | +1 special defense, next electric doubled | Ampharos, Chinchou, Electabuzz, Electrike, Electrode, Elekid, Flaaffy, Lantern, +7 more
- **Mud Shot** | Ground Special | 15 canonical species | -1 speed | Grimer, Groudon, Kabuto, Kabutops, Kingler, Krabby, Marshtomp, Muk, +7 more
- **Acid** | Poison Special | 12 canonical species | 10% -1 special defense | Arbok, Bellossom, Bellsprout, Cradily, Ekans, Gloom, Lileep, Oddish, +4 more
- **Aurora Beam** | Ice Special | 10 canonical species | 10% -1 attack | Cloyster, Dewgong, Octillery, Remoraid, Sealeo, Seel, Shellder, Spheal, +2 more
- **Shadow Ball** | Ghost Special | 10 canonical species | 20% -1 special defense | Banette, Dusclops, Duskull, Gastly, Gengar, Haunter, Misdreavus, Sableye, +2 more
- **False Swipe** | Normal Physical | 9 canonical species | cannot lower below 1 hp | Cubone, Farfetchd, Marowak, Nincada, Ninjask, Scizor, Scyther, Shedinja, +1 more
- **Icy Wind** | Ice Special | 8 canonical species | -1 speed | Dewgong, Glalie, Piloswine, Regice, Seel, Sneasel, Snorunt, Swinub
- **Memento** | Dark Status | 8 canonical species | target -2 attack -2 special attack. user faints | Grimer, Hoppip, Jumpluff, Koffing, Latios, Muk, Skiploom, Weezing
- **Muddy Water** | Water Special | 8 canonical species | 30% -1 accuracy | Barboach, Kyogre, Marshtomp, Quagsire, Swampert, Vaporeon, Whiscash, Wooper
- **Flatter** | Dark Status | 7 canonical species | target +1 special attack and confuse | Illumise, Nidoking, Nidoqueen, NidoranF, NidoranM, Nidorina, Nidorino
- **Iron Tail** | Steel Physical | 7 canonical species | 30% -1 defense | Aggron, Aron, Lairon, Onix, Pikachu, Raichu, Steelix
- **Rock Tomb** | Rock Physical | 6 canonical species | -1 speed | Aggron, Aron, Baltoy, Claydol, Lairon, Sudowoodo
- **Meteor Mash** | Steel Physical | 5 canonical species | 20% +1 attack | Clefable, Clefairy, Jirachi, Metagross, Metang
- **Overheat** | Fire Special | 5 canonical species | user -2 special attack | Cyndaquil, Ho-Oh, Moltres, Quilava, Typhlosion
- **Crush Claw** | Normal Physical | 4 canonical species | 50% -1 defense | Anorith, Armaldo, Sandslash, Zangoose
- **Psycho Boost** | Psychic Special | 4 canonical species | user -2 special attack | Deoxys, DeoxysAtk, DeoxysDef, DeoxysSpd
- **Silver Wind** | Bug Special | 4 canonical species | 10% +1 all stat | Beautifly, Dustox, Ledian, Ledyba
- **Rage** | Normal Physical | 2 canonical species | +1 attack if not hit | Beautifly, Beedrill
- **Luster Purge** | Psychic Special | 1 canonical species | 50% -1 special defense | Latios
- **Mist Ball** | Psychic Special | 1 canonical species | 50% -1 special attack | Latias
- **Octazooka** | Water Special | 1 canonical species | 50% -1 accuracy | Octillery
- **Rock Smash** | Fighting Physical | 1 canonical species | 50% -1 defense | Mudkip
- **Steel Wing** | Steel Physical | 1 canonical species | 10% +1 defense | Skarmory
- **Bubble** | Water Special | 0 canonical species | 10% -1 speed
- **Constrict** | Normal Physical | 0 canonical species | 10% -1 speed

## SWITCH_AND_TRAP (8)

- **Baton Pass** | Normal Status | 24 canonical species | switch and pass effects | Aipom, Celebi, Eevee, Espeon, Flareon, Furret, Girafarig, Gorebyss, +16 more
- **Roar** | Normal Status | 20 canonical species | -6 priority. forces switch. ends wild battle | Aerodactyl, Aggron, Arcanine, Aron, Electrike, Entei, Exploud, Granbull, +12 more
- **Mean Look** | Normal Status | 14 canonical species | prevent switch or flee | Crobat, Dusclops, Duskull, Gastly, Gengar, Golbat, Haunter, Jynx, +6 more
- **Whirlwind** | Normal Status | 12 canonical species | -6 priority. forces switch. ends wild battle | Beautifly, Butterfree, Dustox, Hariyama, Ho-Oh, Lugia, Makuhita, Masquerain, +4 more
- **Ingrain** | Grass Status | 7 canonical species | prevent user flee, 1/16 healing every turn | Cacnea, Cacturne, Cradily, Lileep, Roselia, Sunflora, Tangela
- **Pursuit** | Dark Physical | 5 canonical species | hits switch out for double power | Beedrill, Fearow, Raticate, Rattata, Spearow
- **Block** | Normal Status | 3 canonical species | prevent switch or flee | Nosepass, Snorlax, Sudowoodo
- **Spider Web** | Bug Status | 0 canonical species | prevent switch or flee

## WEATHER_AND_FIELD (9)

- **Rain Dance** | Water Status | 32 canonical species | rain | Azumarill, Blastoise, Castform, CastformH, CastformRain, CastformSun, Dragonair, Dragonite, +24 more
- **Sandstorm** | Rock Status | 17 canonical species | sandstorm | Baltoy, Cacnea, Cacturne, Claydol, Diglett, Dugtrio, Flygon, Larvitar, +9 more
- **Synthesis** | Grass Status | 16 canonical species | 50% healing affected by weather | Bayleef, Bulbasaur, Chikorita, Exeggcute, Exeggutor, Hoppip, Ivysaur, Jumpluff, +8 more
- **Moonlight** | Fairy Status | 10 canonical species | 50% healing affected by weather | Bellossom, Clefairy, Dustox, Gloom, Illumise, Lunatone, Oddish, Umbreon, +2 more
- **Weather Ball** | Normal Special | 8 canonical species | 100 power in weather, changes type | Castform, CastformH, CastformRain, CastformSun, Glalie, Ho-Oh, Lugia, Snorunt
- **Morning Sun** | Normal Status | 3 canonical species | 50% healing affected by weather | Beautifly, Espeon, Solrock
- **Camoflauge** | Normal Status | 0 canonical species | user type change to terrain
- **Nature Power** | Normal Status | 0 canonical species | depends on terrain
- **Secret Power** | Normal Physical | 0 canonical species | 30% status depending on terrain

## IMPLEMENTED (116)

- **Acid Armor** | Poison Status | 0 canonical species | +2 defense
- **Aerial Ace** | Flying Physical | 0 canonical species | (no note)
- **Aeroblast** | Flying Special | 0 canonical species | high crit
- **Agility** | Psychic Status | 0 canonical species | +2 speed
- **Air Cutter** | Flying Special | 0 canonical species | high crit
- **Amnesia** | Psychic Status | 0 canonical species | +2 special defense
- **Barrier** | Psychic Status | 0 canonical species | +2 defense
- **Blizzard** | Ice Special | 0 canonical species | 10% freeze
- **Body Slam** | Normal Physical | 0 canonical species | 30% paralyze
- **Bubble Beam** | Water Special | 0 canonical species | 10% -1 speed
- **Bulk Up** | Fighting Status | 0 canonical species | +1 attack +1 defense
- **Calm Mind** | Psychic Status | 0 canonical species | +1 special attack +1 special defense
- **Charm** | Fairy Status | 0 canonical species | -2 attack
- **Cosmic Power** | Psychic Status | 0 canonical species | +1 defense +1 special defense
- **Cotton Spore** | Grass Status | 0 canonical species | -2 speed
- **Crabhammer** | Water Physical | 0 canonical species | high crit
- **Cross Chop** | Fighting Physical | 0 canonical species | high crit
- **Cut** | Normal Physical | 0 canonical species | (no note)
- **Defense Curl** | Normal Status | 0 canonical species | +1 defense
- **Double Team** | Normal Status | 0 canonical species | +1 evasion
- **Dragon Breath** | Dragon Special | 0 canonical species | 30% paralyze
- **Dragon Claw** | Dragon Physical | 0 canonical species | (no note)
- **Dragon Dance** | Dragon Status | 0 canonical species | +1 attack +1 speed
- **Drill Peck** | Flying Physical | 0 canonical species | (no note)
- **Egg Bomb** | Normal Physical | 0 canonical species | (no note)
- **Ember** | Fire Special | 0 canonical species | 10% burn
- **Extreme Speed** | Normal Physical | 0 canonical species | Priority +2
- **Fake Tears** | Dark Status | 0 canonical species | -2 special defense
- **Feather Dance** | Flying Status | 0 canonical species | -2 attack
- **Feint Attack** | Dark Physical | 0 canonical species | (no note)
- **Fire Blast** | Fire Special | 0 canonical species | 10% burn
- **Fire Punch** | Fire Physical | 0 canonical species | 10% burn
- **Flame Wheel** | Fire Physical | 0 canonical species | 10% burn. thaws frozen user
- **Flamethrower** | Fire Special | 0 canonical species | 10% burn
- **Flash** | Normal Status | 0 canonical species | -1 accuracy
- **Glare** | Normal Status | 0 canonical species | 100% paralyze
- **Grass Whistle** | Grass Status | 0 canonical species | 100% sleep
- **Growl** | Normal Status | 0 canonical species | -1 attack
- **Growth** | Normal Status | 0 canonical species | +1 attack +1 special attack
- **Harden** | Normal Status | 0 canonical species | +1 defense
- **Heat Wave** | Fire Special | 0 canonical species | 10% burn
- **Horn Attack** | Normal Physical | 0 canonical species | (no note)
- **Howl** | Normal Status | 0 canonical species | +1 attack
- **Hydro Pump** | Water Special | 0 canonical species | (no note)
- **Hyper Voice** | Normal Special | 0 canonical species | (no note)
- **Hypnosis** | Psychic Status | 0 canonical species | 100% sleep
- **Ice Beam** | Ice Special | 0 canonical species | 10% freeze
- **Ice Punch** | Ice Physical | 0 canonical species | 10% freeze
- **Iron Defense** | Steel Status | 0 canonical species | +2 defense
- **Karate Chop** | Fighting Physical | 0 canonical species | high crit
- **Kinesis** | Psychic Status | 0 canonical species | -1 accuracy
- **Leaf Blade** | Grass Physical | 0 canonical species | high crit
- **Leer** | Normal Status | 0 canonical species | -1 defense
- **Lick** | Ghost Physical | 0 canonical species | 30% paralyze
- **Lovely Kiss** | Normal Status | 0 canonical species | 100% sleep
- **Mach Punch** | Fighting Physical | 0 canonical species | Priority +1
- **Magical Leaf** | Grass Special | 0 canonical species | (no note)
- **Meditate** | Psychic Status | 0 canonical species | +1 attack
- **Mega Kick** | Normal Physical | 0 canonical species | (no note)
- **Mega Punch** | Normal Physical | 0 canonical species | (no note)
- **Megahorn** | Bug Physical | 0 canonical species | (no note)
- **Metal Sound** | Steel Status | 0 canonical species | -2 special defense
- **Minimize** | Normal Status | 0 canonical species | +2 evasion
- **Moonblast** | Fairy Special | 0 canonical species | 30% -1 special attack
- **Peck** | Flying Physical | 0 canonical species | (no note)
- **Poison Fang** | Poison Physical | 0 canonical species | 50% toxic
- **Poison Gas** | Poison Status | 0 canonical species | 100% poison
- **Poison Powder** | Poison Status | 0 canonical species | 100% poison; powder move
- **Poison Sting** | Poison Physical | 0 canonical species | 30% poison
- **Pound** | Normal Physical | 0 canonical species | (no note)
- **Powder Snow** | Ice Special | 0 canonical species | 10% freeze
- **Psychic** | Psychic Special | 0 canonical species | 10% -1 special defense
- **Quick Attack** | Normal Physical | 0 canonical species | Priority +1
- **Razor Leaf** | Grass Physical | 0 canonical species | high crit
- **Sacred Fire** | Fire Physical | 0 canonical species | 50% burn. thaws frozen user
- **Sand Attack** | Ground Status | 0 canonical species | -1 accuracy
- **Scary Face** | Normal Status | 0 canonical species | -2 speed
- **Scratch** | Normal Physical | 0 canonical species | (no note)
- **Screech** | Normal Status | 0 canonical species | -2 defense
- **Shadow Punch** | Ghost Physical | 0 canonical species | (no note)
- **Sharpen** | Normal Status | 0 canonical species | +1 attack
- **Shock Wave** | Electric Special | 0 canonical species | (no note)
- **Sing** | Normal Status | 0 canonical species | 100% sleep
- **Slam** | Normal Physical | 0 canonical species | (no note)
- **Slash** | Normal Physical | 0 canonical species | high crit
- **Sleep Powder** | Grass Status | 0 canonical species | 100% sleep; powder move
- **Sludge** | Poison Special | 0 canonical species | 30% poison
- **Sludge Bomb** | Poison Special | 0 canonical species | 30% poison
- **Smog** | Poison Special | 0 canonical species | 40% poison
- **Smokescreen** | Normal Status | 0 canonical species | -1 accuracy
- **Spark** | Electric Physical | 0 canonical species | 30% paralyze
- **Spore** | Grass Status | 0 canonical species | 100% sleep; spore move
- **Strength** | Normal Physical | 0 canonical species | (no note)
- **String Shot** | Bug Status | 0 canonical species | -1 speed
- **Stun Spore** | Grass Status | 0 canonical species | 100% paralyze; powder move
- **Sweet Scent** | Normal Status | 0 canonical species | -2 evasion
- **Swift** | Normal Special | 0 canonical species | (no note)
- **Swords Dance** | Normal Status | 0 canonical species | +2 attack
- **Tackle** | Normal Physical | 0 canonical species | (no note)
- **Tail Glow** | Bug Status | 0 canonical species | +3 special attack
- **Tail Whip** | Normal Status | 0 canonical species | -1 defense
- **Thunder** | Electric Special | 0 canonical species | 30% paralyze
- **Thunder Punch** | Electric Physical | 0 canonical species | 10% paralyze
- **Thunder Shock** | Electric Special | 0 canonical species | 10% paralyze
- **Thunder Wave** | Electric Status | 0 canonical species | 100% paralyze
- **Thunderbolt** | Electric Special | 0 canonical species | 10% paralyze
- **Tickle** | Normal Status | 0 canonical species | -1 attack -1 defense
- **Toxic** | Poison Status | 0 canonical species | 100% toxic
- **Vine Whip** | Grass Physical | 0 canonical species | (no note)
- **Vise Grip** | Normal Physical | 0 canonical species | (no note)
- **Vital Throw** | Fighting Physical | 0 canonical species | Priority -1
- **Water Gun** | Water Special | 0 canonical species | (no note)
- **Will-O-Wisp** | Fire Status | 0 canonical species | 100% burn
- **Wing Attack** | Flying Physical | 0 canonical species | (no note)
- **Withdraw** | Water Status | 0 canonical species | +1 defense
- **Zap Cannon** | Electric Special | 0 canonical species | 100% paralyze

