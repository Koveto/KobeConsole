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
VALID_CATEGORIES = {"Physical", "Special"}
SUPPORTED_NOTES = {
    "": 0,
    "+1 priority": 1,
    "+2 priority": 2,
    "-1 priority": -1,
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


def move_note(move_data):
    if not isinstance(move_data, dict) or "note" not in move_data:
        return None
    return str(move_data["note"]).strip()


def is_supported(move_data):
    note = move_note(move_data)
    power = as_int(move_data.get("power")) if isinstance(move_data, dict) else None
    accuracy = as_int(move_data.get("accuracy")) if isinstance(move_data, dict) else None

    return (
        note in SUPPORTED_NOTES
        and move_data.get("category") in VALID_CATEGORIES
        and isinstance(move_data.get("type"), str)
        and bool(move_data.get("type", "").strip())
        and power is not None
        and power > 0
        and accuracy is not None
        and 0 <= accuracy <= 100
    )


def build_move(move_data):
    note = move_note(move_data)
    priority = SUPPORTED_NOTES[note]

    result = {
        "type": move_data["type"],
        "category": move_data["category"],
        "accuracy": as_int(move_data["accuracy"]),
        "power": as_int(move_data["power"]),
        "note": note,
    }

    if priority != 0:
        result["priority"] = priority

    return result


def unique_strings(values):
    result = []
    if not isinstance(values, list):
        return result
    for value in values:
        if isinstance(value, str) and value not in result:
            result.append(value)
    return result


def move_score(move_name, moves, pokemon, prefer_own_type=True):
    move = moves[move_name]
    pokemon_types = set(pokemon.get("types", []))
    stats = pokemon.get("stats", {})
    attack = as_int(stats.get("Atk"), 0)
    special_attack = as_int(stats.get("SpAtk"), 0)
    category_stat = attack if move["category"] == "Physical" else special_attack
    accuracy = 100 if move["accuracy"] == 0 else move["accuracy"]

    return (
        1 if prefer_own_type and move["type"] in pokemon_types else 0,
        category_stat,
        move["power"] * accuracy,
        move["power"],
        accuracy,
        move_name,
    )


def best_move(candidates, moves, pokemon, prefer_own_type=True):
    if not candidates:
        return None
    return max(
        candidates,
        key=lambda name: move_score(
            name,
            moves,
            pokemon,
            prefer_own_type,
        ),
    )


def best_pokemon_for_move(pokemon_list, move_name, moves):
    move = moves[move_name]

    def score(pokemon):
        pokemon_types = set(pokemon.get("types", []))
        stats = pokemon.get("stats", {})
        attack = as_int(stats.get("Atk"), 0)
        special_attack = as_int(stats.get("SpAtk"), 0)
        category_stat = attack if move["category"] == "Physical" else special_attack
        current_moves = pokemon.get("moves", [])

        return (
            1 if move["type"] in pokemon_types else 0,
            category_stat,
            -len(current_moves),
            -as_int(pokemon.get("no"), 999999),
        )

    return max(pokemon_list, key=score)


def main():
    source_moves_file = load_json(MOVES_SOURCE_PATH)
    source_stats_file = load_json(STATS_SOURCE_PATH)

    source_moves = source_moves_file.get("moves")
    source_pokemon = source_stats_file.get("pokemon")

    if not isinstance(source_moves, dict):
        raise ValueError('pkmn_moves_1207.json needs a top-level "moves" object.')
    if not isinstance(source_pokemon, list):
        raise ValueError('pkmn_stats_1207.json needs a top-level "pokemon" list.')

    supported_moves = {
        name: build_move(data)
        for name, data in source_moves.items()
        if is_supported(data)
    }

    if len(supported_moves) < MIN_LEARNSET_SIZE:
        raise ValueError("Fewer than four supported moves were found.")

    output_stats = copy.deepcopy(source_stats_file)
    pokemon_list = [
        pokemon
        for pokemon in output_stats["pokemon"]
        if isinstance(pokemon, dict)
    ]

    changes = []

    # Start from each species' old list, retaining only currently supported
    # moves. This preserves useful old assignments without changing any other
    # Pokemon fields.
    for pokemon in pokemon_list:
        old_moves = unique_strings(pokemon.get("moves", []))
        new_moves = [name for name in old_moves if name in supported_moves]
        pokemon["moves"] = new_moves

    # Guarantee that every implemented move appears in at least one learnset.
    used_moves = {
        move_name
        for pokemon in pokemon_list
        for move_name in pokemon.get("moves", [])
    }

    for move_name in supported_moves:
        if move_name in used_moves:
            continue

        pokemon = best_pokemon_for_move(
            pokemon_list,
            move_name,
            supported_moves,
        )
        pokemon["moves"].append(move_name)
        used_moves.add(move_name)
        changes.append(
            f'ADDED FOR COVERAGE: {move_name} -> {pokemon.get("name", "UNKNOWN")}'
        )

    # Guarantee at least four moves, favoring each Pokemon's own type and
    # stronger attacking category. If same-type choices run out, use another
    # supported move.
    for pokemon in pokemon_list:
        while len(pokemon["moves"]) < MIN_LEARNSET_SIZE:
            candidates = [
                name
                for name in supported_moves
                if name not in pokemon["moves"]
            ]

            selected = best_move(
                candidates,
                supported_moves,
                pokemon,
                prefer_own_type=True,
            )

            if selected is None:
                break

            pokemon["moves"].append(selected)
            changes.append(
                f'ADDED FOR MINIMUM: {selected} -> {pokemon.get("name", "UNKNOWN")}'
            )

    # Sort each reconstructed learnset so same-type and stat-appropriate moves
    # are shown first. This changes only the moves field.
    for pokemon in pokemon_list:
        pokemon["moves"].sort(
            key=lambda name: move_score(
                name,
                supported_moves,
                pokemon,
                prefer_own_type=True,
            ),
            reverse=True,
        )

    move_usage = {name: 0 for name in supported_moves}
    errors = []

    for pokemon in pokemon_list:
        moves = pokemon.get("moves", [])

        if len(moves) < MIN_LEARNSET_SIZE:
            errors.append(
                f'{pokemon.get("name", "UNKNOWN")} has only {len(moves)} moves.'
            )

        for move_name in moves:
            if move_name not in supported_moves:
                errors.append(
                    f'{pokemon.get("name", "UNKNOWN")} references missing move {move_name}.'
                )
            else:
                move_usage[move_name] += 1

    for move_name, count in move_usage.items():
        if count == 0:
            errors.append(f"{move_name} is learned by no Pokemon.")

    save_json(MOVES_OUTPUT_PATH, {"moves": supported_moves})
    save_json(STATS_OUTPUT_PATH, output_stats)

    lines = [
        "SUPPORTED MOVE DATA REBUILD REPORT",
        "",
        f"Source moves: {len(source_moves)}",
        f"Supported moves: {len(supported_moves)}",
        f"Pokemon: {len(pokemon_list)}",
        f"Validation errors: {len(errors)}",
        "",
        "MOVE USAGE:",
    ]

    for move_name in sorted(move_usage, key=str.casefold):
        lines.append(f"  {move_name}: {move_usage[move_name]}")

    lines.extend(["", "VALIDATION ERRORS:"])
    lines.extend(f"  {error}" for error in errors) if errors else lines.append("  NONE")
    lines.extend(["", "AUTOMATIC ADDITIONS:"])
    lines.extend(f"  {change}" for change in changes) if changes else lines.append("  NONE")

    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")

    print(f"Created: {MOVES_OUTPUT_PATH.name}")
    print(f"Created: {STATS_OUTPUT_PATH.name}")
    print(f"Created: {REPORT_PATH.name}")
    print(f"Validation errors: {len(errors)}")

    if errors:
        raise RuntimeError(
            "Validation failed. Review pkmn_move_rebuild_report.txt."
        )


if __name__ == "__main__":
    main()
