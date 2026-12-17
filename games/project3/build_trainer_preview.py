"""Preview the first ten themed trainers. Never overwrites trainers.json.
Run from project3: python build_trainer_preview.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data' if (ROOT / 'data' / 'pkmn_stats.json').exists() else ROOT

TEAM_PLANS = [
 ('RUBY', ['Swellow','Raichu','Wailord','Breloom','Claydol','Blaziken']),
 ('SAPPHIRE', ['Swampert','Sceptile','Gardevoir','Manectric','Flygon','Milotic']),
 ('BRENDAN', ['Sceptile','Swellow','Breloom','Aggron','Flygon','Walrein']),
 ('MAY', ['Blaziken','Gardevoir','Altaria','Ludicolo','Roselia','Milotic']),
 ('RED', ['Venusaur','Charizard','Blastoise','Pikachu','Snorlax','Lapras']),
 ('LEAF', ['Venusaur','Clefable','Ninetales','Vaporeon','Pidgeot','Nidoqueen']),
 ('STEVEN', ['Metagross','Aggron','Skarmory','Claydol','Cradily','Armaldo']),
 ('MAXIE', ['Camerupt','Torkoal','Houndoom','Mightyena','Crobat','Weezing']),
 ('ARCHIE', ['Sharpedo','Crawdaunt','Tentacruel','Gyarados','Walrein','Kingdra']),
 ('ROXANNE', ['Golem','Rhydon','Omastar','Kabutops','Aerodactyl','Aggron']),
]

def read(name):
    path = DATA / name
    with path.open(encoding='utf-8') as f:
        return json.load(f)

def choose_moves(species, implemented):
    options = [m for m in species['moves'] if m in implemented]
    if not options:
        raise ValueError('No valid move: ' + species['name'])
    stats = species['stats']
    preferred_cat = 'Physical' if stats['Atk'] >= stats['SpAtk'] else 'Special'
    def score(move_name):
        m = implemented[move_name]
        category = m.get('category')
        power = m.get('power', 0)
        return (
            (100 if m.get('type') in species['types'] else 0)
            + (35 if category == preferred_cat else 10 if category != 'Status' else 0)
            + (0 if category == 'Status' else min(120, power or 0))
            + (5 if m.get('critical_stage') else 0)
        )
    return sorted(options, key=lambda n: (-score(n), options.index(n)))[:4]

def pokemon_record(species, moves):
    stats = species['stats']
    physical = stats['Atk'] >= stats['SpAtk']
    evs = [4,252,0,0,0,252] if physical else [4,0,0,252,0,252]
    return {
        'species_no': species['no'], 'nickname': species['name'], 'level': 100,
        'nature': 'Adamant' if physical else 'Modest', 'gender': '♂',
        'is_shiny': False, 'front_sprite_number': 0, 'back_sprite_number': 0,
        'evs': evs, 'ivs': [31]*6, 'moves': moves, 'status': None
    }

def main():
    species = {p['name']:p for p in read('pkmn_stats.json')['pokemon']}
    implemented = read('pkmn_moves.json')['moves']
    existing = read('trainers.json')['trainers']
    plan = read('trainer_roster_plan.json')['trainer_entries']
    preview=[]
    for sprite,(name,roster) in enumerate(TEAM_PLANS):
        if len(name)>10 or len(roster)!=6:
            raise ValueError('Bad trainer: '+name)
        if plan[sprite]['sprite_description'].upper()!=name:
            raise ValueError('Sprite order mismatch: '+name)
        team=[]
        for spname in roster:
            if spname not in species:
                raise ValueError('Unknown species: '+spname)
            sp=species[spname]
            moves=choose_moves(sp,implemented)
            team.append(pokemon_record(sp,moves))
        preview.append({'name':name,'sprite':sprite,'team':team})
    # Ensure every trainer uses the uploaded schema and legal fields.
    assert len(preview)==10
    assert all(len(t['team'])==6 for t in preview)
    assert all(all(m in species[p['nickname']]['moves'] and m in implemented for m in p['moves']) for t in preview for p in t['team'])
    out=DATA / 'trainers_first10_preview.json'
    out.write_text(json.dumps({'trainers':preview}, ensure_ascii=False, indent=1)+'\n',encoding='utf-8')
    print('Existing trainers preserved:',len(existing))
    print('Preview trainers:',len(preview))
    for t in preview:
        print(t['sprite'],t['name'],':',', '.join(p['nickname'] for p in t['team']))
    print('All moves: legal in active learnsets and implemented')
    print('Preview:',out)
    print('ACTIVE trainers.json NOT modified')

if __name__=='__main__':
    main()
