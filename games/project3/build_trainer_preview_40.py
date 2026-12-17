"""Generate a cumulative 40-trainer preview (sprites 0-39).
Never overwrites active trainers.json; uses active species/move data.
Place next to build_trainer_preview.py and data/ JSON files.
"""
import json
from pathlib import Path
from build_trainer_preview import DATA, TEAM_PLANS, choose_moves, pokemon_record, read

# Name, six project species. Index in this list + 10 = sprite index.
SECOND_BATCH = [
 ('BRAWLY', ['Hariyama','Machamp','Breloom','Medicham','Heracross','Hitmontop']),
 ('WATTSON', ['Manectric','Magneton','Ampharos','Electrode','Raichu','Electabuzz']),
 ('FLANNERY', ['Torkoal','Camerupt','Magcargo','Ninetales','Rapidash','Blaziken']),
 ('NORMAN', ['Slaking','Exploud','Zangoose','Linoone','Kangaskhan','Snorlax']),
 ('WINONA', ['Altaria','Skarmory','Swellow','Pelipper','Pidgeot','Tropius']),
 ('TATE&LIZA', ['Lunatone','Solrock','Claydol','Xatu','Gardevoir','Alakazam']),
 ('WALLACE', ['Milotic','Wailord','Ludicolo','Whiscash','Tentacruel','Gyarados']),
 ('SIDNEY', ['Absol','Mightyena','Shiftry','Cacturne','Crawdaunt','Houndoom']),
 ('PHOEBE', ['Dusclops','Banette','Sableye','Gengar','Misdreavus','Shedinja']),
 ('GLACIA', ['Walrein','Glalie','Dewgong','Cloyster','Jynx','Lapras']),
 ('DRAKE', ['Salamence','Flygon','Kingdra','Altaria','Dragonite','Gyarados']),
 ('BIRCH', ['Sceptile','Blaziken','Swampert','Linoone','Swellow','Breloom']),
 ('WALLY', ['Gardevoir','Altaria','Roselia','Magneton','Delcatty','Absol']),
 ('JUAN', ['Kingdra','Milotic','Walrein','Crawdaunt','Whiscash','Ludicolo']),
 ('WALLACE2', ['Milotic','Gyarados','Starmie','Kingdra','Ludicolo','Wailord']),
 ('BLUE1', ['Pidgeot','Alakazam','Rhydon','Exeggutor','Gyarados','Charizard']),
 ('BLUE2', ['Pidgeot','Alakazam','Rhydon','Arcanine','Exeggutor','Blastoise']),
 ('BLUE3', ['Pidgeot','Alakazam','Rhydon','Gyarados','Arcanine','Venusaur']),
 ('BROCK', ['Golem','Onix','Rhydon','Kabutops','Omastar','Aerodactyl']),
 ('MISTY', ['Starmie','Golduck','Lapras','Vaporeon','Kingdra','Gyarados']),
 ('LT SURGE', ['Raichu','Electrode','Magneton','Electabuzz','Ampharos','Jolteon']),
 ('ERIKA', ['Vileplume','Victreebel','Tangela','Bellossom','Jumpluff','Venusaur']),
 ('KOGA', ['Weezing','Muk','Crobat','Venomoth','Arbok','Tentacruel']),
 ('SABRINA', ['Alakazam','Mr. Mime','Espeon','Hypno','Slowking','Xatu']),
 ('BLAINE', ['Arcanine','Rapidash','Magmar','Ninetales','Flareon','Charizard']),
 ('GIOVANNI', ['Rhydon','Nidoking','Nidoqueen','Dugtrio','Persian','Golem']),
 ('LORELEI', ['Lapras','Dewgong','Cloyster','Jynx','Slowbro','Walrein']),
 ('BRUNO', ['Machamp','Hitmonlee','Hitmonchan','Onix','Steelix','Hariyama']),
 ('AGATHA', ['Gengar','Arbok','Crobat','Misdreavus','Banette','Weezing']),
 ('LANCE', ['Dragonite','Gyarados','Aerodactyl','Kingdra','Salamence','Flygon']),
]

def main():
    species = {p['name']:p for p in read('pkmn_stats.json')['pokemon']}
    moves = read('pkmn_moves.json')['moves']
    plan=read('trainer_roster_plan.json')['trainer_entries']
    entries=[]
    for index,(name,roster) in enumerate(TEAM_PLANS + SECOND_BATCH):
        if len(name)>10 or len(roster)!=6:
            raise ValueError('Bad trainer name/team at '+str(index))
        label=plan[index]['sprite_description'].upper()
        if index<10 and label!=name:
            raise ValueError('Previous sprite mapping changed at '+str(index))
        if index>=10 and not (label.replace(' ','').startswith(name.replace(' ','').replace('2','').replace('1','').replace('3','')) or (index==15 and label=='TATE AND LIZA')):
            raise ValueError(f'Sprite mapping mismatch {index}: {name} / {label}')
        team=[]
        for species_name in roster:
            if species_name not in species:
                raise ValueError('Unknown species '+species_name+' at '+str(index))
            p=species[species_name]
            picked=choose_moves(p,moves)
            team.append(pokemon_record(p,picked))
        entries.append({'name':name,'sprite':index,'team':team})
    if len({t['name'] for t in entries})!=len(entries):
        raise ValueError('Repeated trainer name')
    for trainer in entries:
        for p in trainer['team']:
            sp=next(x for x in species.values() if x['no']==p['species_no'])
            assert len(p['moves'])<=4 and len(p['moves'])>=1
            assert all(m in moves and m in sp['moves'] for m in p['moves'])
    out=DATA/'trainers_first40_preview.json'
    out.write_text(json.dumps({'trainers':entries},indent=1,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Preview trainers:',len(entries))
    print('Team members:',sum(len(t['team']) for t in entries))
    print('Sprites:',entries[0]['sprite'],'to',entries[-1]['sprite'])
    print('Output:',out)
    print('ACTIVE trainers.json not modified')
    for t in entries[10:]:
        print(t['sprite'],t['name'],':',', '.join(p['nickname'] for p in t['team']))

if __name__=='__main__':
    main()
