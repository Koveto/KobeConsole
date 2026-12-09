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
MAX_DESCRIPTION_LENGTH = 28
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

DEBUFF_NOTES = {
    "-1 attack",
    "-1 defense",
    "-1 attack -1 defense",
    "-2 attack",
    "-2 defense",
    "-2 special defense",
    "-2 speed",
}

STAT_MOVE_NOTES = BUFF_NOTES | DEBUFF_NOTES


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


def is_valid_stat_effect(effect):
    if not isinstance(effect, dict):
        return False

    if effect.get("effect") != "STAT_STAGE":
        return False

    target = str(effect.get("target", "")).upper()
    stat_name = str(effect.get("stat", "")).upper()
    stages = as_int(effect.get("stages"))
    chance = as_int(effect.get("chance"), 100)

    if stat_name not in STAT_NAMES:
        return False

    if stages is None or stages == 0 or chance != 100:
        return False

    if target == "SELF":
        return stages > 0

    if target == "OPPONENT":
        return stages < 0

    return False


def is_supported_move(move_data):
    if not isinstance(move_data, dict):
        return False

    if not has_valid_common_fields(move_data):
        return False

    note = get_note(move_data)
    category = move_data.get("category")
    power = as_int(move_data.get("power"))

    if note == "":
        return (
            category in DAMAGE_CATEGORIES
            and power is not None
            and power > 0
        )

    if note in PRIORITY_NOTES:
        return (
            category in DAMAGE_CATEGORIES
            and power is not None
            and power > 0
        )

    if note in STAT_MOVE_NOTES:
        description = move_data.get("description")
        effects = move_data.get("effects")

        return (
            category == "Status"
            and power == 0
            and isinstance(description, str)
            and bool(description.strip())
            and len(description.strip()) <= MAX_DESCRIPTION_LENGTH
            and isinstance(effects, list)
            and len(effects) > 0
            and all(
                is_valid_stat_effect(effect)
                for effect in effects
            )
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

    if note in STAT_MOVE_NOTES:
        result["description"] = str(
            move_data["description"]
        ).strip()
        result["effects"] = copy.deepcopy(
            move_data["effects"]
        )

    return result


def unique_strings(values):
    result = []

    if not isinstance(values, list):
        return result

    for value in values:
        if isinstance(value, str) and value not in result:
            result.append(value)

    return result


def get_move_effect_stats(move):
    return {
        str(effect.get("stat", "")).upper()
        for effect in move.get("effects", [])
        if isinstance(effect, dict)
    }


def move_score(move_name, moves, pokemon):
    move = moves[move_name]
    pokemon_types = set(pokemon.get("types", []))
    stats = pokemon.get("stats", {})
    category = move["category"]

    same_type = 1 if move["type"] in pokemon_types else 0

    if category == "Physical":
        role_score = 3
        relevant_stat = as_int(stats.get("Atk"), 0)
        strength = (
            move["power"]
            * (
                100
                if move["accuracy"] == 0
                else move["accuracy"]
            )
        )

    elif category == "Special":
        role_score = 3
        relevant_stat = as_int(stats.get("SpAtk"), 0)
        strength = (
            move["power"]
            * (
                100
                if move["accuracy"] == 0
                else move["accuracy"]
            )
        )

    else:
        effect_stats = get_move_effect_stats(move)
        role_score = 1
        relevant_stat = max(
            as_int(stats.get("Atk"), 0)
            if "ATK" in effect_stats else 0,
            as_int(stats.get("Def"), 0)
            if "DEF" in effect_stats else 0,
            as_int(stats.get("SpAtk"), 0)
            if "SPA" in effect_stats else 0,
            as_int(stats.get("SpDef"), 0)
            if "SPD" in effect_stats else 0,
            as_int(stats.get("Spd"), 0)
            if "SPE" in effect_stats else 0,
        )
        strength = sum(
            abs(as_int(effect.get("stages"), 0))
            for effect in move.get("effects", [])
            if isinstance(effect, dict)
        ) * 100

    return (
        same_type,
        role_score,
        relevant_stat,
        strength,
        move_name,
    )


def choose_best_move(candidates, moves, pokemon):
    if not candidates:
        return None

    return max(
        candidates,
        key=lambda name: move_score(
            name,
            moves,
            pokemon,
        ),
    )


def choose_best_pokemon_for_move(
    pokemon_list,
    move_name,
    moves,
):
    move = moves[move_name]

    def score(pokemon):
        return (
            1
            if move["type"] in set(pokemon.get("types", []))
            else 0,
            -len(pokemon.get("moves", [])),
            move_score(move_name, moves, pokemon),
            -as_int(pokemon.get("no"), 999999),
        )

    return max(
        pokemon_list,
        key=score,
    )


def count_stat_moves(moves, target):
    return sum(
        1
        for move in moves.values()
        if any(
            isinstance(effect, dict)
            and effect.get("target") == target
            for effect in move.get("effects", [])
        )
    )


def main():
    source_move_file = load_json(
        MOVES_SOURCE_PATH
    )
    source_stat_file = load_json(
        STATS_SOURCE_PATH
    )

    source_moves = source_move_file.get(
        "moves"
    )
    source_pokemon = source_stat_file.get(
        "pokemon"
    )

    if not isinstance(source_moves, dict):
        raise ValueError(
            'pkmn_moves_1207.json needs a top-level "moves" object.'
        )

    if not isinstance(source_pokemon, list):
        raise ValueError(
            'pkmn_stats_1207.json needs a top-level "pokemon" list.'
        )

    supported_moves = {
        name: build_supported_move(data)
        for name, data in source_moves.items()
        if is_supported_move(data)
    }

    if len(supported_moves) < MIN_LEARNSET_SIZE:
        raise ValueError(
            "Fewer than four supported moves were found."
        )

    output_stats = copy.deepcopy(
        source_stat_file
    )

    pokemon_list = [
        pokemon
        for pokemon in output_stats["pokemon"]
        if isinstance(pokemon, dict)
    ]

    if len(pokemon_list) == 0:
        raise ValueError(
            "No Pokemon records were found."
        )

    additions = []

    # Preserve legal source assignments and remove unsupported moves.
    for pokemon in pokemon_list:
        old_moves = unique_strings(
            pokemon.get("moves", [])
        )
        pokemon["moves"] = [
            name
            for name in old_moves
            if name in supported_moves
        ]

    # Ensure every implemented move is learned by at least one Pokemon.
    used_moves = {
        move_name
        for pokemon in pokemon_list
        for move_name in pokemon.get("moves", [])
    }

    for move_name in supported_moves:
        if move_name in used_moves:
            continue

        pokemon = choose_best_pokemon_for_move(
            pokemon_list,
            move_name,
            supported_moves,
        )

        pokemon["moves"].append(
            move_name
        )
        used_moves.add(
            move_name
        )
        additions.append(
            "COVERAGE: "
            f"{move_name} -> "
            f"{pokemon.get('name', 'UNKNOWN')}"
        )

    # Ensure every Pokemon has at least four implemented moves.
    for pokemon in pokemon_list:
        while (
            len(pokemon["moves"])
            < MIN_LEARNSET_SIZE
        ):
            candidates = [
                name
                for name in supported_moves
                if name not in pokemon["moves"]
            ]

            selected = choose_best_move(
                candidates,
                supported_moves,
                pokemon,
            )

            if selected is None:
                break

            pokemon["moves"].append(
                selected
            )
            additions.append(
                "MINIMUM: "
                f"{selected} -> "
                f"{pokemon.get('name', 'UNKNOWN')}"
            )

    # Keep output deterministic and place stronger/type-matching moves first.
    for pokemon in pokemon_list:
        pokemon["moves"].sort(
            key=lambda name: move_score(
                name,
                supported_moves,
                pokemon,
            ),
            reverse=True,
        )

    usage = {
        name: 0
        for name in supported_moves
    }
    errors = []

    for pokemon in pokemon_list:
        learnset = pokemon.get(
            "moves",
            [],
        )

        if len(learnset) < MIN_LEARNSET_SIZE:
            errors.append(
                f"{pokemon.get('name', 'UNKNOWN')} "
                f"has only {len(learnset)} moves."
            )

        if len(learnset) != len(set(learnset)):
            errors.append(
                f"{pokemon.get('name', 'UNKNOWN')} "
                "has duplicate moves."
            )

        for move_name in learnset:
            if move_name not in supported_moves:
                errors.append(
                    f"{pokemon.get('name', 'UNKNOWN')} "
                    f"has unsupported move {move_name}."
                )
            else:
                usage[move_name] += 1

    for move_name, count in usage.items():
        if count == 0:
            errors.append(
                f"{move_name} is learned by no Pokemon."
            )

    self_buff_count = count_stat_moves(
        supported_moves,
        "SELF",
    )
    opponent_debuff_count = count_stat_moves(
        supported_moves,
        "OPPONENT",
    )

    save_json(
        MOVES_OUTPUT_PATH,
        {
            "moves": supported_moves,
        },
    )
    save_json(
        STATS_OUTPUT_PATH,
        output_stats,
    )

    lines = [
        "SUPPORTED MOVE DATA REBUILD REPORT",
        "",
        f"Source moves: {len(source_moves)}",
        f"Supported moves: {len(supported_moves)}",
        (
            "Supported damaging moves: "
            f"{sum(1 for move in supported_moves.values() if move['category'] in DAMAGE_CATEGORIES)}"
        ),
        (
            "Supported status moves: "
            f"{sum(1 for move in supported_moves.values() if move['category'] == 'Status')}"
        ),
        f"Supported self-buff moves: {self_buff_count}",
        (
            "Supported opponent-debuff moves: "
            f"{opponent_debuff_count}"
        ),
        f"Pokemon: {len(pokemon_list)}",
        f"Validation errors: {len(errors)}",
        "",
        "MOVE USAGE:",
    ]

    lines.extend(
        f"  {name}: {usage[name]}"
        for name in sorted(
            usage,
            key=str.casefold,
        )
    )

    lines.extend([
        "",
        "VALIDATION ERRORS:",
    ])

    if errors:
        lines.extend(
            f"  {error}"
            for error in errors
        )
    else:
        lines.append(
            "  NONE"
        )

    lines.extend([
        "",
        "AUTOMATIC ADDITIONS:",
    ])

    if additions:
        lines.extend(
            f"  {addition}"
            for addition in additions
        )
    else:
        lines.append(
            "  NONE"
        )

    REPORT_PATH.write_text(
        "\n".join(lines),
        encoding="utf-8",
    )

    print(
        f"Created: {MOVES_OUTPUT_PATH.name}"
    )
    print(
        f"Created: {STATS_OUTPUT_PATH.name}"
    )
    print(
        f"Created: {REPORT_PATH.name}"
    )
    print(
        f"Supported moves: {len(supported_moves)}"
    )
    print(
        "Supported opponent-debuff moves: "
        f"{opponent_debuff_count}"
    )
    print(
        f"Validation errors: {len(errors)}"
    )

    if opponent_debuff_count != 11:
        raise RuntimeError(
            "Expected exactly 11 supported opponent-debuff moves. "
            "Review pkmn_moves_1207.json and the rebuild report."
        )

    if errors:
        raise RuntimeError(
            "Validation failed. Review "
            "pkmn_move_rebuild_report.txt."
        )


if __name__ == "__main__":
    main()
