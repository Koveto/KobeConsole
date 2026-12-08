import copy
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
MOVES_PATH = BASE_DIR / "pkmn_moves.json"
STATS_PATH = BASE_DIR / "pkmn_stats.json"

IMPLEMENTED_MOVES_PATH = BASE_DIR / "pkmn_moves_implemented.json"
NEW_STATS_PATH = BASE_DIR / "pkmn_stats_new.json"
REPORT_PATH = BASE_DIR / "pkmn_move_update_report.txt"

MIN_LEARNSET_SIZE = 4
VALID_CATEGORIES = {"Physical", "Special"}

# If a Pokemon still has fewer than four moves after same-type moves are
# considered, these types are preferred as broadly useful coverage.
COVERAGE_TYPE_ORDER = [
    "Normal",
    "Ground",
    "Rock",
    "Fighting",
    "Dark",
    "Ghost",
    "Steel",
    "Flying",
    "Psychic",
    "Ice",
    "Electric",
    "Grass",
    "Water",
    "Fire",
    "Poison",
    "Bug",
    "Dragon",
    "Fairy",
]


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


def is_implemented_move(move_data):
    """Return True only for moves supported by the current damage engine."""

    if not isinstance(move_data, dict):
        return False

    note = str(move_data.get("note", "")).strip()
    category = move_data.get("category")
    power = as_int(move_data.get("power"))
    accuracy = as_int(move_data.get("accuracy"))
    move_type = move_data.get("type")

    if note != "":
        return False

    if category not in VALID_CATEGORIES:
        return False

    # A power of 0 can mean variable or special damage, which the current
    # ordinary damage implementation does not support.
    if power is None or power <= 0:
        return False

    # Accuracy 0 is intentionally valid and means the move bypasses the
    # accuracy roll. Other values must be ordinary percentages.
    if accuracy is None or not 0 <= accuracy <= 100:
        return False

    if not isinstance(move_type, str) or not move_type.strip():
        return False

    return True


def move_score(move_name, move_data, pokemon, preferred_types):
    """Rank fallback moves deterministically without claiming canon legality."""

    move_type = move_data["type"]
    category = move_data["category"]
    power = as_int(move_data["power"], 0)
    accuracy = as_int(move_data["accuracy"], 0)

    stats = pokemon.get("stats", {})
    attack = as_int(stats.get("Atk"), 0)
    special_attack = as_int(stats.get("SpAtk"), 0)

    category_stat = attack if category == "Physical" else special_attack
    strongest_stat = max(attack, special_attack, 1)

    stab_bonus = 100000 if move_type in preferred_types else 0
    category_bonus = int(1000 * category_stat / strongest_stat)

    # Accuracy 0 means the move bypasses the accuracy check, so rank it as
    # fully reliable for fallback selection.
    effective_accuracy = 100 if accuracy == 0 else accuracy
    expected_power = power * effective_accuracy

    return (
        stab_bonus,
        category_bonus,
        expected_power,
        power,
        effective_accuracy,
        move_name,
    )


def choose_best_candidate(candidate_names, implemented_moves, pokemon, preferred_types):
    if not candidate_names:
        return None

    return max(
        candidate_names,
        key=lambda name: move_score(
            name,
            implemented_moves[name],
            pokemon,
            preferred_types,
        ),
    )


def append_unique(move_list, move_name):
    if move_name in move_list:
        return False

    move_list.append(move_name)
    return True


def revise_pokemon_moves(pokemon, implemented_moves, moves_by_type):
    original_moves = pokemon.get("moves", [])

    if not isinstance(original_moves, list):
        original_moves = []

    revised_moves = []
    removed_moves = []
    added_moves = []

    # Preserve the original order of every existing move supported by the
    # current engine. Remove missing, noted, status, zero-power, and duplicate
    # entries.
    for move_name in original_moves:
        if not isinstance(move_name, str):
            removed_moves.append((str(move_name), "not a move name"))
            continue

        if move_name not in implemented_moves:
            removed_moves.append((move_name, "missing or unsupported"))
            continue

        if move_name in revised_moves:
            removed_moves.append((move_name, "duplicate"))
            continue

        revised_moves.append(move_name)

    pokemon_types = [
        pokemon_type
        for pokemon_type in pokemon.get("types", [])
        if isinstance(pokemon_type, str)
    ]

    # Try to give the Pokemon at least one implemented move matching each of
    # its own types. Existing matching moves are preserved and count here.
    for pokemon_type in pokemon_types:
        has_type_move = any(
            implemented_moves[move_name]["type"] == pokemon_type
            for move_name in revised_moves
        )

        if has_type_move:
            continue

        candidates = [
            move_name
            for move_name in moves_by_type.get(pokemon_type, [])
            if move_name not in revised_moves
        ]

        selected = choose_best_candidate(
            candidates,
            implemented_moves,
            pokemon,
            set(pokemon_types),
        )

        if selected is not None and append_unique(revised_moves, selected):
            added_moves.append((selected, f"same type: {pokemon_type}"))

    # Fill short learnsets with additional same-type moves first.
    same_type_candidates = [
        move_name
        for pokemon_type in pokemon_types
        for move_name in moves_by_type.get(pokemon_type, [])
        if move_name not in revised_moves
    ]

    while len(revised_moves) < MIN_LEARNSET_SIZE and same_type_candidates:
        selected = choose_best_candidate(
            same_type_candidates,
            implemented_moves,
            pokemon,
            set(pokemon_types),
        )

        if selected is None:
            break

        same_type_candidates.remove(selected)

        if append_unique(revised_moves, selected):
            added_moves.append((selected, "same-type fallback"))

    # If fewer than four remain, borrow implemented off-type moves. These are
    # engine-legal, but this script does not claim that every fallback is
    # canonically learnable by the species.
    for coverage_type in COVERAGE_TYPE_ORDER:
        if len(revised_moves) >= MIN_LEARNSET_SIZE:
            break

        candidates = [
            move_name
            for move_name in moves_by_type.get(coverage_type, [])
            if move_name not in revised_moves
        ]

        selected = choose_best_candidate(
            candidates,
            implemented_moves,
            pokemon,
            set(),
        )

        if selected is not None and append_unique(revised_moves, selected):
            added_moves.append((selected, f"off-type fallback: {coverage_type}"))

    # Final safety net in case the type order missed a type present in the
    # input data.
    all_candidates = [
        move_name
        for move_name in implemented_moves
        if move_name not in revised_moves
    ]

    while len(revised_moves) < MIN_LEARNSET_SIZE and all_candidates:
        selected = choose_best_candidate(
            all_candidates,
            implemented_moves,
            pokemon,
            set(),
        )

        if selected is None:
            break

        all_candidates.remove(selected)

        if append_unique(revised_moves, selected):
            added_moves.append((selected, "general fallback"))

    pokemon["moves"] = revised_moves

    return removed_moves, added_moves


def main():
    moves_file = load_json(MOVES_PATH)
    stats_file = load_json(STATS_PATH)

    all_moves = moves_file.get("moves")
    pokemon_list = stats_file.get("pokemon")

    if not isinstance(all_moves, dict):
        raise ValueError('pkmn_moves.json must contain a top-level "moves" object.')

    if not isinstance(pokemon_list, list):
        raise ValueError('pkmn_stats.json must contain a top-level "pokemon" list.')

    implemented_moves = {
        move_name: copy.deepcopy(move_data)
        for move_name, move_data in all_moves.items()
        if is_implemented_move(move_data)
    }

    rejected_moves = {
        move_name: move_data
        for move_name, move_data in all_moves.items()
        if move_name not in implemented_moves
    }

    if len(implemented_moves) < MIN_LEARNSET_SIZE:
        raise ValueError(
            "Fewer than four implemented moves were found. "
            "Check note, category, power, and accuracy fields."
        )

    moves_by_type = {}

    for move_name, move_data in implemented_moves.items():
        moves_by_type.setdefault(move_data["type"], []).append(move_name)

    revised_stats = copy.deepcopy(stats_file)
    report_lines = []
    pokemon_with_changes = 0
    pokemon_below_minimum = []

    for pokemon in revised_stats["pokemon"]:
        if not isinstance(pokemon, dict):
            continue

        removed_moves, added_moves = revise_pokemon_moves(
            pokemon,
            implemented_moves,
            moves_by_type,
        )

        if removed_moves or added_moves:
            pokemon_with_changes += 1

            report_lines.append(
                f'#{pokemon.get("no", "?")} {pokemon.get("name", "UNKNOWN")}'
            )

            for move_name, reason in removed_moves:
                report_lines.append(f"  REMOVED: {move_name} ({reason})")

            for move_name, reason in added_moves:
                report_lines.append(f"  ADDED: {move_name} ({reason})")

            report_lines.append(
                "  FINAL: " + ", ".join(pokemon.get("moves", []))
            )
            report_lines.append("")

        if len(pokemon.get("moves", [])) < MIN_LEARNSET_SIZE:
            pokemon_below_minimum.append(pokemon.get("name", "UNKNOWN"))

    # Final validation.
    invalid_references = []

    for pokemon in revised_stats["pokemon"]:
        if not isinstance(pokemon, dict):
            continue

        for move_name in pokemon.get("moves", []):
            if move_name not in implemented_moves:
                invalid_references.append(
                    f'{pokemon.get("name", "UNKNOWN")}: {move_name}'
                )

    implemented_output = {
        "moves": implemented_moves
    }

    save_json(IMPLEMENTED_MOVES_PATH, implemented_output)
    save_json(NEW_STATS_PATH, revised_stats)

    summary = [
        "PKMN MOVE UPDATE REPORT",
        "",
        f"Moves read: {len(all_moves)}",
        f"Implemented moves with blank notes: {len(implemented_moves)}",
        f"Rejected moves: {len(rejected_moves)}",
        f"Pokemon read: {len(pokemon_list)}",
        f"Pokemon with changed learnsets: {pokemon_with_changes}",
        f"Pokemon below four moves: {len(pokemon_below_minimum)}",
        f"Invalid move references after revision: {len(invalid_references)}",
        "",
        "IMPORTANT:",
        "Off-type fallback moves are valid in the current engine, but are not",
        "guaranteed to be canonically learnable by the species.",
        "",
    ]

    if pokemon_below_minimum:
        summary.append("POKEMON BELOW FOUR MOVES:")
        summary.extend(f"  {name}" for name in pokemon_below_minimum)
        summary.append("")

    if invalid_references:
        summary.append("INVALID REFERENCES:")
        summary.extend(f"  {entry}" for entry in invalid_references)
        summary.append("")

    summary.append("LEARNSET CHANGES:")
    summary.append("")
    summary.extend(report_lines)

    REPORT_PATH.write_text("\n".join(summary), encoding="utf-8")

    print(f"Read {len(all_moves)} moves.")
    print(f"Implemented {len(implemented_moves)} blank-note damaging moves.")
    print(f"Rejected {len(rejected_moves)} unsupported moves.")
    print(f"Revised {len(pokemon_list)} Pokemon learnsets.")
    print(f"Created: {IMPLEMENTED_MOVES_PATH.name}")
    print(f"Created: {NEW_STATS_PATH.name}")
    print(f"Created: {REPORT_PATH.name}")

    if pokemon_below_minimum or invalid_references:
        raise RuntimeError(
            "Validation failed. Review pkmn_move_update_report.txt."
        )


if __name__ == "__main__":
    main()
