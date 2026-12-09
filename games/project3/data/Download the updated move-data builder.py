import copy
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
MOVES_SOURCE_PATH = BASE_DIR / "pkmn_moves_1207.json"
STATS_SOURCE_PATH = BASE_DIR / "pkmn_stats_1207.json"
MOVES_OUTPUT_PATH = BASE_DIR / "pkmn_moves_new.json"
STATS_OUTPUT_PATH = BASE_DIR / "pkmn_stats_new.json"
REPORT_PATH = BASE_DIR / "pkmn_move_rebuild_report.txt"

MIN_LEARNSET_SIZE = 4
DAMAGE_CATEGORIES = {"Physical", "Special"}
STAT_NAMES = {"ATK", "DEF", "SPA", "SPD", "SPE"}

PRIORITY_NOTES = {
    "+1 priority": 1,
    "+2 priority": 2,
    "-1 priority": -1,
}

BUFF_NOTES = {
    "+1 attack",
    "+1 defense",
    "+1 attack +1 defense",
    "+1 attack +1 special attack",
    "+1 attack +1 speed",
    "+1 defense +1 special defense",
    "+1 special attack +1 special defense",
    "+2 attack",
    "+2 defense",
    "+2 special defense",
    "+2 speed",
    "+3 special attack",
}


def load_json(path):
    with path.open("r", encoding="utf-8") as infile:
        return json.load(infile)


def save_json(path, data):
    with path.open("w", encoding="utf-8") as outfile:
        json.dump(data, outfile, indent=4, ensure_ascii=False)
        outfile.write("\n")


def as_int(value, default=None):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def get_note(move_data):
    if not isinstance(move_data, dict) or "note" not in move_data:
        return None
    return str(move_data["note"]).strip()


def has_valid_common_fields(move_data):
    accuracy = as_int(move_data.get("accuracy"))
    move_type = move_data.get("type")
    return (
        isinstance(move_type, str)
        and bool(move_type.strip())
        and accuracy is not None
        and 0 <= accuracy <= 100
    )


def is_valid_buff_effect(effect):
    if not isinstance(effect, dict):
        return False
    if effect.get("effect") != "STAT_STAGE":
        return False
    if effect.get("target") != "SELF":
        return False
    if str(effect.get("stat", "")).upper() not in STAT_NAMES:
        return False
    stages = as_int(effect.get("stages"))
    chance = as_int(effect.get("chance"), 100)
    return stages is not None and stages != 0 and chance == 100


def is_supported_move(move_data):
    if not isinstance(move_data, dict) or not has_valid_common_fields(move_data):
        return False

    note = get_note(move_data)
    category = move_data.get("category")
    power = as_int(move_data.get("power"))

    if note == "":
        return category in DAMAGE_CATEGORIES and power is not None and power > 0

    if note in PRIORITY_NOTES:
        return category in DAMAGE_CATEGORIES and power is not None and power > 0

    if note in BUFF_NOTES:
        effects = move_data.get("effects")
        return (
            category == "Status"
            and power == 0
            and isinstance(move_data.get("description"), str)
            and bool(move_data.get("description", "").strip())
            and isinstance(effects, list)
            and len(effects) > 0
            and all(is_valid_buff_effect(effect) for effect in effects)
        )

    return False


def build_supported_move(move_data):
    note = get_note(move_data)
    result = {
        "type": move_data["type"],
        "category": move_data["category"],
        "accuracy": as_int(move_data["accuracy"]),
        "power": as_int(move_data["power"]),
        "note": note,
    }

    if note in PRIORITY_NOTES:
        result["priority"] = PRIORITY_NOTES[note]

    if note in BUFF_NOTES:
        result["description"] = str(move_data["description"]).strip()
        result["effects"] = copy.deepcopy(move_data["effects"])

    return result


def unique_strings(values):
    result = []
    if not isinstance(values, list):
        return result
    for value in values:
        if isinstance(value, str) and value not in result:
            result.append(value)
    return result


def move_score(move_name, moves, pokemon):
    move = moves[move_name]
    pokemon_types = set(pokemon.get("types", []))
    stats = pokemon.get("stats", {})
    category = move["category"]

    if category == "Physical":
        relevant_stat = as_int(stats.get("Atk"), 0)
        expected_damage = move["power"] * (100 if move["accuracy"] == 0 else move["accuracy"])
        role_score = 3
    elif category == "Special":
        relevant_stat = as_int(stats.get("SpAtk"), 0)
        expected_damage = move["power"] * (100 if move["accuracy"] == 0 else move["accuracy"])
        role_score = 3
    else:
        effect_stats = {
            str(effect.get("stat", "")).upper()
            for effect in move.get("effects", [])
            if isinstance(effect, dict)
        }
        relevant_stat = max(
            [
                as_int(stats.get("Atk"), 0) if "ATK" in effect_stats else 0,
                as_int(stats.get("SpAtk"), 0) if "SPA" in effect_stats else 0,
                as_int(stats.get("Def"), 0) if "DEF" in effect_stats else 0,
                as_int(stats.get("SpDef"), 0) if "SPD" in effect_stats else 0,
                as_int(stats.get("Spd"), 0) if "SPE" in effect_stats else 0,
            ]
        )
        expected_damage = sum(
            abs(as_int(effect.get("stages"), 0))
            for effect in move.get("effects", [])
            if isinstance(effect, dict)
        ) * 100
        role_score = 1

    return (
        1 if move["type"] in pokemon_types else 0,
        role_score,
        relevant_stat,
        expected_damage,
        move_name,
    )


def choose_best_move(candidates, moves, pokemon):
    if not candidates:
        return None
    return max(candidates, key=lambda name: move_score(name, moves, pokemon))


def choose_best_pokemon_for_move(pokemon_list, move_name, moves):
    move = moves[move_name]

    def score(pokemon):
        return (
            1 if move["type"] in set(pokemon.get("types", [])) else 0,
            -len(pokemon.get("moves", [])),
            move_score(move_name, moves, pokemon),
            -as_int(pokemon.get("no"), 999999),
        )

    return max(pokemon_list, key=score)


def main():
    source_move_file = load_json(MOVES_SOURCE_PATH)
    source_stat_file = load_json(STATS_SOURCE_PATH)
    source_moves = source_move_file.get("moves")
    source_pokemon = source_stat_file.get("pokemon")

    if not isinstance(source_moves, dict):
        raise ValueError('pkmn_moves_1207.json needs a top-level "moves" object.')
    if not isinstance(source_pokemon, list):
        raise ValueError('pkmn_stats_1207.json needs a top-level "pokemon" list.')

    supported_moves = {
        name: build_supported_move(data)
        for name, data in source_moves.items()
        if is_supported_move(data)
    }

    if len(supported_moves) < MIN_LEARNSET_SIZE:
        raise ValueError("Fewer than four supported moves were found.")

    output_stats = copy.deepcopy(source_stat_file)
    pokemon_list = [pokemon for pokemon in output_stats["pokemon"] if isinstance(pokemon, dict)]
    additions = []

    # Preserve old assignments that are now supported. Change no Pokemon field
    # except the moves list.
    for pokemon in pokemon_list:
        old_moves = unique_strings(pokemon.get("moves", []))
        pokemon["moves"] = [name for name in old_moves if name in supported_moves]

    # Ensure every implemented move appears in at least one learnset. Prefer a
    # Pokemon sharing the move's type, then a short current learnset.
    used_moves = {
        move_name
        for pokemon in pokemon_list
        for move_name in pokemon.get("moves", [])
    }

    for move_name in supported_moves:
        if move_name in used_moves:
            continue
        pokemon = choose_best_pokemon_for_move(pokemon_list, move_name, supported_moves)
        pokemon["moves"].append(move_name)
        used_moves.add(move_name)
        additions.append(
            f'COVERAGE: {move_name} -> {pokemon.get("name", "UNKNOWN")}'
        )

    # Ensure every Pokemon has at least four implemented moves. Prefer own-type
    # moves; if necessary, use another supported move.
    for pokemon in pokemon_list:
        while len(pokemon["moves"]) < MIN_LEARNSET_SIZE:
            candidates = [
                name for name in supported_moves
                if name not in pokemon["moves"]
            ]
            selected = choose_best_move(candidates, supported_moves, pokemon)
            if selected is None:
                break
            pokemon["moves"].append(selected)
            additions.append(
                f'MINIMUM: {selected} -> {pokemon.get("name", "UNKNOWN")}'
            )

    # Keep each learnset deterministic and useful: own-type moves first, then
    # damaging moves, then stat-appropriate choices.
    for pokemon in pokemon_list:
        pokemon["moves"].sort(
            key=lambda name: move_score(name, supported_moves, pokemon),
            reverse=True,
        )

    usage = {name: 0 for name in supported_moves}
    errors = []

    for pokemon in pokemon_list:
        learnset = pokemon.get("moves", [])
        if len(learnset) < MIN_LEARNSET_SIZE:
            errors.append(f'{pokemon.get("name", "UNKNOWN")} has only {len(learnset)} moves.')
        for move_name in learnset:
            if move_name not in supported_moves:
                errors.append(f'{pokemon.get("name", "UNKNOWN")} has invalid move {move_name}.')
            else:
                usage[move_name] += 1

    for move_name, count in usage.items():
        if count == 0:
            errors.append(f"{move_name} is learned by no Pokemon.")

    save_json(MOVES_OUTPUT_PATH, {"moves": supported_moves})
    save_json(STATS_OUTPUT_PATH, output_stats)

    lines = [
        "SUPPORTED MOVE DATA REBUILD REPORT",
        "",
        f"Source moves: {len(source_moves)}",
        f"Supported moves: {len(supported_moves)}",
        f"Supported damaging moves: {sum(1 for move in supported_moves.values() if move['category'] in DAMAGE_CATEGORIES)}",
        f"Supported status moves: {sum(1 for move in supported_moves.values() if move['category'] == 'Status')}",
        f"Pokemon: {len(pokemon_list)}",
        f"Validation errors: {len(errors)}",
        "",
        "MOVE USAGE:",
    ]
    lines.extend(f"  {name}: {usage[name]}" for name in sorted(usage, key=str.casefold))
    lines.extend(["", "VALIDATION ERRORS:"])
    lines.extend(f"  {error}" for error in errors) if errors else lines.append("  NONE")
    lines.extend(["", "AUTOMATIC ADDITIONS:"])
    lines.extend(f"  {addition}" for addition in additions) if additions else lines.append("  NONE")
    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")

    print(f"Created: {MOVES_OUTPUT_PATH.name}")
    print(f"Created: {STATS_OUTPUT_PATH.name}")
    print(f"Created: {REPORT_PATH.name}")
    print(f"Supported moves: {len(supported_moves)}")
    print(f"Validation errors: {len(errors)}")

    if errors:
        raise RuntimeError("Validation failed. Review pkmn_move_rebuild_report.txt.")


if __name__ == "__main__":
    main()
