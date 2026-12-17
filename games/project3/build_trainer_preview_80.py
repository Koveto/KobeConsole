"""Generate cumulative sprite 0-79 trainer preview. Never overwrites trainers.json."""
import json
from build_trainer_preview import DATA, choose_moves, pokemon_record, read
from build_trainer_preview_40 import TEAM_PLANS, SECOND_BATCH

# New original trainer designs in exact order of sprite descriptions 40-79.
THIRD_BATCH = [
 ('MARINA', ['Milotic','Starmie','Lapras','Kingdra','Gorebyss','Vaporeon']),
 ('DARIUS', ['Dragonite','Salamence','Flygon','Gyarados','Absol','Charizard']),
 ('SKYE', ['Pidgeot','Fearow','Noctowl','Swellow','Skarmory','Altaria']),
 ('KAGE', ['Crobat','Ninjask','Arbok','Weezing','Sableye','Gengar']),
 ('MISTELLE', ['Pelipper','Ludicolo','Milotic','Walrein','Kingdra','Altaria']),
 ('BECKETT', ['Beedrill','Butterfree','Pinsir','Heracross','Scizor','Armaldo']),
 ('BRUTUS', ['Machamp','Hariyama','Aggron','Kingler','Blastoise','Golem']),
 ('DEXTER', ['Magneton','Porygon2','Alakazam','Electrode','Claydol','Metagross']),
 ('MELIA', ['Blissey','Chansey','Wigglytuff','Clefable','Miltank','Meganium']),
 ('ROWAN', ['Sceptile','Breloom','Donphan','Flygon','Tropius','Arcanine']),
 ('SYLVIA', ['Meganium','Bellossom','Ninetales','Xatu','Milotic','Altaria']),
 ('MAGNUS', ['Camerupt','Houndoom','Magcargo','Torkoal','Weezing','Mightyena']),
 ('TABITHA', ['Camerupt','Houndoom','Crobat','Mightyena','Torkoal','Aggron']),
 ('DAHLIA', ['Roserade','Bellossom','Gardevoir','Milotic','Ninetales','Altaria']),
 ('GRAHAM', ['Flygon','Claydol','Armaldo','Cradily','Sandslash','Aggron']),
 ('ACE FINN', ['Salamence','Metagross','Swampert','Heracross','Gengar','Manectric']),
 ('ACE IVY', ['Gardevoir','Milotic','Salamence','Sceptile','Absol','Metagross']),
 ('HOLLIS', ['Snorlax','Blissey','Kangaskhan','Wigglytuff','Miltank','Clefable']),
 ('EMBER', ['Magmar','Ninetales','Arcanine','Rapidash','Camerupt','Torkoal']),
 ('PARKER', ['Pidgeot','Furret','Butterfree','Raticate','Noctowl','Beedrill']),
 ('JUNIPER', ['Bellossom','Azumarill','Delcatty','Roselia','Swellow','Beautifly']),
 ('ORION', ['Alakazam','Espeon','Xatu','Hypno','Claydol','Gardevoir']),
 ('SELENE', ['Gardevoir','Lunatone','Espeon','Misdreavus','Grumpig','Xatu']),
 ('LUCY', ['Delcatty','Azumarill','Raichu','Butterfree','Wigglytuff','Pidgeot']),
 ('HENRY', ['Kangaskhan','Snorlax','Blissey','Machamp','Pidgeot','Arcanine']),
 ('SURF TWINS', ['Starmie','Seaking','Gyarados','Lanturn','Golduck','Azumarill']),
 ('MASTERS', ['Machamp','Hitmonlee','Hitmonchan','Hitmontop','Medicham','Hariyama']),
 ('MATT', ['Sharpedo','Crawdaunt','Mightyena','Tentacruel','Gyarados','Golbat']),
 ('SHELLY', ['Sharpedo','Tentacruel','Walrein','Crawdaunt','Kingdra','Pelipper']),
 ('AXEL', ['Houndoom','Crobat','Weezing','Muk','Arbok','Gengar']),
 ('RIPTIDE', ['Sharpedo','Crawdaunt','Tentacruel','Golduck','Gyarados','Kingler']),
 ('TWIN STARS', ['Plusle','Minun','Clefable','Wigglytuff','Espeon','Umbreon']),
 ('CORAL', ['Milotic','Gorebyss','Seaking','Starmie','Luvdisc','Vaporeon']),
 ('BUGSY JR', ['Butterfree','Beedrill','Ariados','Pinsir','Heracross','Scizor']),
 ('ELIOT', ['Pidgeot','Raticate','Raichu','Furret','Noctowl','Alakazam']),
 ('REGINALD', ['Persian','Snorlax','Arcanine','Alakazam','Lapras','Dragonite']),
 ('HONOR ROLL', ['Plusle','Minun','Pikachu','Raichu','Clefable','Gardevoir']),
 ('KENZO', ['Machamp','Hitmonlee','Hitmonchan','Hariyama','Medicham','Breloom']),
 ('MAGMA JOE', ['Camerupt','Magcargo','Torkoal','Weezing','Golbat','Mightyena']),
 ('AQUA NORA', ['Sharpedo','Crawdaunt','Golduck','Tentacruel','Seaking','Walrein']),
]
# The project only covers the first 392 species, so make local substitutions.
SUBSTITUTIONS = {'Roserade':'Roselia','Lanturn':'Ampharos'}

def main():
    species={p['name']:p for p in read('pkmn_stats.json')['pokemon']}
    moves=read('pkmn_moves.json')['moves']
    plan=read('trainer_roster_plan.json')['trainer_entries']
    definitions=TEAM_PLANS+SECOND_BATCH+THIRD_BATCH
    if len(definitions)!=80: raise ValueError('Expected 80 designs')
    entries=[]
    for idx,(name,roster) in enumerate(definitions):
        if len(name)>10 or len(roster)!=6: raise ValueError('Invalid name/team '+str(idx))
        if idx<40 and idx<10 and name!=plan[idx]['sprite_description'].upper():
            raise ValueError('Sprite order mismatch '+str(idx))
        team=[]
        for requested in roster:
            species_name=SUBSTITUTIONS.get(requested, requested)
            if species_name not in species: raise ValueError(f'{idx} {name}: missing {species_name}')
            sp=species[species_name]
            team.append(pokemon_record(sp, choose_moves(sp,moves)))
        if len({member['species_no'] for member in team})!=6:
            raise ValueError('Duplicate species '+name)
        entries.append({'name':name,'sprite':idx,'team':team})
    if len({t['name'] for t in entries})!=80:
        raise ValueError('Trainer names are not unique')
    for t in entries:
        assert len(t['team'])==6
        for member in t['team']:
            sp=next(p for p in species.values() if p['no']==member['species_no'])
            assert 1<=len(member['moves'])<=4
            assert len(set(member['moves']))==len(member['moves'])
            assert all(m in moves and m in sp['moves'] for m in member['moves'])
    out=DATA/'trainers_first80_preview.json'
    out.write_text(json.dumps({'trainers':entries},ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
    print('Validated',len(entries),'trainers,',sum(len(t['team']) for t in entries),'Pokemon')
    print('Unique trainer names: OK; sprites 0-79: OK; legal implemented moves: OK')
    print('ACTIVE trainers.json not modified')
    print('Output:',out)
    for t in entries[40:]:
        print(t['sprite'],t['name'],':',', '.join(next(p['name'] for p in species.values() if p['no']==m['species_no']) for m in t['team']))
if __name__=='__main__': main()
