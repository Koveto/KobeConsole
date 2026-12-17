"""Generate cumulative first 120 trainers, plus a full-evolution coverage audit.
Does not modify trainers.json. Needs the two earlier preview generator scripts.
"""
import json
from build_trainer_preview import DATA, choose_moves, pokemon_record, read
from build_trainer_preview_40 import TEAM_PLANS, SECOND_BATCH
from build_trainer_preview_80 import THIRD_BATCH

FOURTH_BATCH = [
 ('PEARL', ['Gorebyss','Huntail','Relicanth','Luvdisc','Seaking','Octillery']),
 ('MORGAN', ['Misdreavus','Banette','Sableye','Xatu','Chimecho','Gengar']),
 ('NURSE JO', ['Blissey','Wigglytuff','Clefable','Miltank','Meganium','Azumarill']),
 ('JOEY', ['Raticate','Furret','Pidgeot','Fearow','Noctowl','Linoone']),
 ('REEF', ['Sharpedo','Crawdaunt','Huntail','Octillery','Seaking','Whiscash']),
 ('HEX', ['Misdreavus','Gengar','Banette','Dusclops','Chimecho','Sableye']),
 ('CAPTAIN', ['Kingler','Machamp','Hariyama','Lapras','Tentacruel','Poliwrath']),
 ('VICTOR', ['Tyranitar','Metagross','Salamence','Dragonite','Raikou','Suicune']),
 ('ASTRA', ['Lunatone','Solrock','Xatu','Espeon','Gardevoir','Chimecho']),
 ('LASS ELLA', ['Delcatty','Wigglytuff','Granbull','Flareon','Bellossom','Mawile']),
 ('MAGMA FAY', ['Magcargo','Camerupt','Torkoal','Mightyena','Weezing','Houndoom']),
 ('LENS DUO', ['Smeargle','Kecleon','Ditto','Castform','Delcatty','Porygon2']),
 ('SOPHIE', ['Beautifly','Dustox','Butterfree','Sunflora','Ledian','Swellow']),
 ('TIMMY', ['Raticate','Furret','Mightyena','Linoone','Spinda','Vigoroth']),
 ('ANABEL', ['Raikou','Snorlax','Alakazam','Latios','Swampert','Entei']),
 ('TUCKER', ['Salamence','Metagross','Latias','Charizard','Swampert','Tyranitar']),
 ('SPENSER', ['Slaking','Suicune','Arcanine','Lapras','Slowking','Milotic']),
 ('GRETA', ['Heracross','Umbreon','Shedinja','Machamp','Medicham','Hitmontop']),
 ('NOLAND', ['Registeel','Regirock','Regice','Porygon2','Electrode','Metagross']),
 ('LUCY PIKE', ['Seviper','Shuckle','Milotic','Lanturn','Steelix','Arbok']),
 ('BRANDON', ['Regirock','Regice','Registeel','Groudon','Kyogre','Rayquaza']),
 ('BOULDER', ['Sudowoodo','Golem','Rhydon','Steelix','Donphan','Sandslash']),
 ('BELLE', ['Ninetales','Rapidash','Delcatty','Blissey','Flareon','Luvdisc']),
 ('CORBIN', ['Mantine','Octillery','Relicanth','Huntail','Gorebyss','Wailord']),
 ('FINN', ['Seaking','Azumarill','Quagsire','Politoed','Dewgong','Lanturn']),
 ('DUO KAI', ['Plusle','Minun','Volbeat','Illumise','Solrock','Lunatone']),
 ('RIFF', ['Exploud','Electabuzz','Ampharos','Manectric','Magneton','Jolteon']),
 ('BUG BEN', ['Parasect','Venomoth','Dustox','Masquerain','Volbeat','Illumise']),
 ('DECKHAND', ['Kingler','Poliwrath','Machamp','Tentacruel','Crawdaunt','Relicanth']),
 ('SCOUT MAX', ['Shiftry','Cacturne','Tropius','Meganium','Sunflora','Jumpluff']),
 ('SCOUT MIA', ['Bellossom','Masquerain','Beautifly','Delcatty','Mawile','Sunflora']),
 ('DEX FAN', ['Porygon2','Kecleon','Ditto','Unown','Wobbuffet','Smeargle']),
 ('NOLAN', ['Magneton','Porygon2','Electrode','Xatu','Claydol','Grumpig']),
 ('ROCCO', ['Golem','Magcargo','Relicanth','Armaldo','Cradily','Sudowoodo']),
 ('BLAZE', ['Houndoom','Weezing','Muk','Arbok','Skarmory','Crobat']),
 ('BUG HUNTER', ['Yanma','Ledian','Ariados','Scyther','Pinsir','Heracross']),
 ('BUILDER', ['Machamp','Hariyama','Donphan','Aggron','Steelix','Golem']),
 ('REELER', ['Seaking','Kingler','Octillery','Lanturn','Whiscash','Relicanth']),
 ('TORREN', ['Feraligatr','Gyarados','Poliwrath','Tentacruel','Walrein','Sharpedo']),
 ('CORA', ['Luvdisc','Corsola','Gorebyss','Huntail','Mantine','Milotic']),
]
# Valid original project species substitutions, documented for reproducibility.
SUBSTITUTIONS={'Lanturn':'Lantern'}

# Explicit species numbers that evolve to another species within the project's
# supported generation-1-to-3 Pokédex. Other base Species/form entries are
# considered fully evolved IN PROJECT. This is deliberately not a modern-gen
# fully-evolved declaration; e.g. Magneton is terminal within the project.
NONFINAL_IDS = {
 1,2,4,5,7,8,10,11,13,14,16,17,19,21,23,25,27,29,30,32,33,35,37,39,41,42,43,44,
 46,48,50,52,54,56,58,60,61,63,64,66,67,69,70,72,74,75,77,79,81,84,86,88,90,92,93,
 95,96,98,100,102,104,109,111,113,116,117,118,120,123,129,133,137,138,140,147,148,
 152,153,155,156,158,159,161,163,165,167,170,172,173,174,175,177,179,180,183,187,188,
 191,194,198,200,204,209,216,218,220,223,228,231,233,236,238,239,240,246,247,
 252,253,255,256,258,259,261,263,265,266,268,270,271,273,274,276,278,280,281,283,285,
 287,288,290,293,294,296,298,300,304,305,307,309,316,318,320,322,325,328,329,331,
 333,339,341,343,345,347,349,356,358,363,364,366,367,369,374,375,377,378
}
# Some entries have canonical later-generation evolutions, but are terminal in this roster.
# Alternate forms are not distinct species for coverage requirements.
ALT_FORM_IDS={352,353,354,390,391,392}

def main():
    species_by_name={p['name']:p for p in read('pkmn_stats.json')['pokemon']}
    by_id={p['no']:p for p in species_by_name.values()}
    moves=read('pkmn_moves.json')['moves']
    plan=read('trainer_roster_plan.json')['trainer_entries']
    prior=read('trainers_first80_preview.json')['trainers']
    assert len(prior)==80
    trainers=list(prior)
    for index,(name,roster) in enumerate(FOURTH_BATCH,start=80):
        assert 1<=len(name)<=10 and len(roster)==6, (index,name)
        team=[]
        for requested in roster:
            n=SUBSTITUTIONS.get(requested, requested)
            if n not in species_by_name:
                raise ValueError(f'{index} {name}: unknown species {n}')
            p=species_by_name[n]
            picked=choose_moves(p,moves)
            team.append(pokemon_record(p,picked))
        if len({member['species_no'] for member in team})!=6:
            raise ValueError('Duplicate team member for '+name)
        trainers.append({'name':name,'sprite':index,'team':team})
    assert len({t['name'] for t in trainers})==120
    for t in trainers:
        for member in t['team']:
            p=by_id[member['species_no']]
            assert 1<=len(member['moves'])<=4
            assert len(set(member['moves']))==len(member['moves'])
            assert all(m in p['moves'] and m in moves for m in member['moves'])
    # Ensure the previously accepted 80 entries are byte-equivalent as Python objects.
    prior=read('trainers_first80_preview.json')['trainers']
    assert trainers[:80]==prior, 'The previously approved 80 entries must not change'
    represented={m['species_no'] for t in trainers for m in t['team']}
    target=set(by_id)-NONFINAL_IDS-ALT_FORM_IDS
    missing=sorted(target-represented)
    out=DATA/'trainers_first120_preview.json'
    out.write_text(json.dumps({'trainers':trainers},indent=1,ensure_ascii=False)+'\n',encoding='utf-8')
    audit={
      'definition':'Fully evolved = terminal form among species 1-392 in project, excluding special alternate forms',
      'target_count':len(target), 'represented_count':len(target&represented),
      'remaining_count':len(missing),
      'remaining':[{'species_no':n,'name':by_id[n]['name']} for n in missing],
      'note':'Provisional manual evolution mapping, review before final 162 trainer promotion.'
    }
    ap=DATA/'trainer_final_evolution_coverage_120.json'
    ap.write_text(json.dumps(audit,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Trainers:',len(trainers),'Pokemon:',sum(len(t['team']) for t in trainers))
    print('Prior 80 entries preserved exactly: YES')
    print('Species target:',len(target),'represented:',len(target&represented),'remaining:',len(missing))
    print('Unrepresented:',', '.join(by_id[n]['name'] for n in missing))
    print('Preview:',out,'\nAudit:',ap)
    print('ACTIVE trainers.json not modified')
if __name__=='__main__':main()
