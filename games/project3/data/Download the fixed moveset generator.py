import argparse
import json
import os
import shutil
import tempfile
from collections import Counter
from pathlib import Path


MINIMUM_MOVE_COUNT = 4
DEFAULT_MOVE_COUNT = 4


def find_existing_path(filename):
    requested_path = Path(filename)

    if requested_path.is_absolute():
        return requested_path

    script_directory = Path(__file__).resolve().parent

    project_directory = (
        script_directory
        if script_directory.name.lower() != "data"
        else script_directory.parent
    )

    candidates = (
        project_directory / "data" / requested_path,
        project_directory / requested_path,
        script_directory / requested_path,
        script_directory / "data" / requested_path,
        Path.cwd() / "data" / requested_path,
        Path.cwd() / requested_path,
    )

    checked_paths = []

    for candidate in candidates:
        candidate = candidate.resolve()

        if candidate in checked_paths:
            continue

        checked_paths.append(candidate)

        if candidate.exists():
            return candidate

    checked_text = "\n".join(str(path) for path in checked_paths)

    raise FileNotFoundError(
        f"Could not find {filename}.\n"
        "Checked:\n"
        f"{checked_text}"
    )


def load_json(path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def atomic_write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists():
        backup_path = path.with_suffix(path.suffix + ".bak")
        shutil.copy2(path, backup_path)
        print(f"Backup: {backup_path}")

    file_descriptor, temporary_name = tempfile.mkstemp(
        prefix=path.name + ".",
        suffix=".tmp",
        dir=str(path.parent),
        text=True,
    )

    try:
        with os.fdopen(file_descriptor, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=1, ensure_ascii=False)
            file.write("\n")

        os.replace(temporary_name, path)

    except Exception:
        try:
            os.remove(temporary_name)
        except OSError:
            pass
        raise


def normalize_type(value):
    return str(value).strip().lower()


def get_pokemon_types(pokemon):
    return [
        normalize_type(type_name)
        for type_name in pokemon.get("types", [])
        if normalize_type(type_name)
    ]


def get_numeric_stat(pokemon, stat_name):
    try:
        return float(pokemon.get("stats", {}).get(stat_name, 0))
    except (TypeError, ValueError):
        return 0.0


def get_move_power(move_data):
    try:
        return max(0.0, float(move_data.get("power", 0)))
    except (TypeError, ValueError):
        return 0.0


def get_move_accuracy(move_data):
    try:
        accuracy = float(move_data.get("accuracy", 0))
    except (TypeError, ValueError):
        accuracy = 0.0

    if accuracy <= 0:
        return 100.0

    return max(0.0, min(100.0, accuracy))


def move_fit_score(pokemon, move_name, move_data, assignment_counts):
    pokemon_types = set(get_pokemon_types(pokemon))
    move_type = normalize_type(move_data.get("type", ""))
    category = str(move_data.get("category", "")).strip()

    attack = get_numeric_stat(pokemon, "Atk")
    special_attack = get_numeric_stat(pokemon, "SpAtk")
    speed = get_numeric_stat(pokemon, "Spd")
    power = get_move_power(move_data)
    accuracy = get_move_accuracy(move_data)

    score = 0.0

    if move_type in pokemon_types:
        score += 140.0

    if category == "Physical":
        score += attack * 0.22
        score -= max(0.0, special_attack - attack) * 0.10
        score += power * 0.10
        score += accuracy * 0.02

    elif category == "Special":
        score += special_attack * 0.22
        score -= max(0.0, attack - special_attack) * 0.10
        score += power * 0.10
        score += accuracy * 0.02

    elif category == "Status":
        score += 18.0
        score += speed * 0.03
        score += accuracy * 0.02

    score -= assignment_counts[move_name] * 5.0

    return score


def rank_moves_for_pokemon(
    pokemon,
    move_data_by_name,
    assignment_counts,
    required_type=None,
    excluded_moves=None,
):
    if excluded_moves is None:
        excluded_moves = set()

    required_type = normalize_type(required_type) if required_type else None

    candidates = []

    for move_name, move_data in move_data_by_name.items():
        if move_name in excluded_moves:
            continue

        if required_type is not None:
            move_type = normalize_type(move_data.get("type", ""))
            if move_type != required_type:
                continue

        candidates.append(move_name)

    return sorted(
        candidates,
        key=lambda move_name: (
            -move_fit_score(
                pokemon,
                move_name,
                move_data_by_name[move_name],
                assignment_counts,
            ),
            assignment_counts[move_name],
            move_name,
        ),
    )


def add_move(pokemon, move_name, assignment_counts):
    if move_name in pokemon["moves"]:
        return False

    pokemon["moves"].append(move_name)
    assignment_counts[move_name] += 1
    return True


def build_initial_movesets(pokemon_list, move_data_by_name):
    assignment_counts = Counter()

    for pokemon in pokemon_list:
        pokemon["moves"] = []

    # First reserve one same-type move for each of the Pokemon's types when
    # the implemented move pool contains that type.
    available_move_types = {
        normalize_type(move_data.get("type", ""))
        for move_data in move_data_by_name.values()
    }

    for pokemon in pokemon_list:
        for pokemon_type in get_pokemon_types(pokemon):
            if pokemon_type not in available_move_types:
                continue

            ranked = rank_moves_for_pokemon(
                pokemon,
                move_data_by_name,
                assignment_counts,
                required_type=pokemon_type,
                excluded_moves=set(pokemon["moves"]),
            )

            if ranked:
                add_move(pokemon, ranked[0], assignment_counts)

    # Fill the remaining default slots with the best-fitting unique moves.
    for pokemon in pokemon_list:
        while len(pokemon["moves"]) < DEFAULT_MOVE_COUNT:
            ranked = rank_moves_for_pokemon(
                pokemon,
                move_data_by_name,
                assignment_counts,
                excluded_moves=set(pokemon["moves"]),
            )

            if not ranked:
                raise ValueError(
                    f"Could not give {pokemon.get('name', 'UNKNOWN')} "
                    f"{DEFAULT_MOVE_COUNT} unique moves"
                )

            add_move(pokemon, ranked[0], assignment_counts)

    return assignment_counts


def pokemon_has_type_move(pokemon, required_type, move_data_by_name):
    required_type = normalize_type(required_type)

    return any(
        normalize_type(move_data_by_name[move_name].get("type", ""))
        == required_type
        for move_name in pokemon.get("moves", [])
    )


def can_replace_slot(pokemon, slot_index, move_data_by_name):
    moves = pokemon.get("moves", [])

    if not (0 <= slot_index < len(moves)):
        return False

    replaced_move = moves[slot_index]
    replaced_type = normalize_type(
        move_data_by_name[replaced_move].get("type", "")
    )

    pokemon_types = get_pokemon_types(pokemon)

    # Do not remove the only move representing one of the Pokemon's own types.
    if replaced_type in pokemon_types:
        same_type_count = sum(
            1
            for move_name in moves
            if normalize_type(move_data_by_name[move_name].get("type", ""))
            == replaced_type
        )

        if same_type_count <= 1:
            return False

    return True


def choose_coverage_replacement(
    pokemon_list,
    move_name,
    move_data,
    move_data_by_name,
    assignment_counts,
):
    best_choice = None

    for pokemon_index, pokemon in enumerate(pokemon_list):
        if move_name in pokemon.get("moves", []):
            continue

        incoming_fit = move_fit_score(
            pokemon,
            move_name,
            move_data,
            assignment_counts,
        )

        for slot_index, old_move_name in enumerate(pokemon.get("moves", [])):
            if not can_replace_slot(pokemon, slot_index, move_data_by_name):
                continue

            old_fit = move_fit_score(
                pokemon,
                old_move_name,
                move_data_by_name[old_move_name],
                assignment_counts,
            )

            replacement_score = incoming_fit - old_fit

            candidate = (
                replacement_score,
                -int(pokemon.get("no", 999999)),
                -slot_index,
                pokemon_index,
                slot_index,
            )

            if best_choice is None or candidate > best_choice:
                best_choice = candidate

    if best_choice is None:
        return None

    return best_choice[3], best_choice[4]


def ensure_global_move_coverage(
    pokemon_list,
    move_data_by_name,
    assignment_counts,
):
    # Iterate because replacing a move may make the displaced move temporarily
    # unassigned. The loop ends only when every implemented move appears in at
    # least one first-four default moveset.
    maximum_passes = len(move_data_by_name) * 4 + 10

    for _ in range(maximum_passes):
        missing_moves = [
            move_name
            for move_name in move_data_by_name
            if assignment_counts[move_name] <= 0
        ]

        if not missing_moves:
            return

        progress_made = False

        for move_name in missing_moves:
            replacement = choose_coverage_replacement(
                pokemon_list,
                move_name,
                move_data_by_name[move_name],
                move_data_by_name,
                assignment_counts,
            )

            if replacement is None:
                raise ValueError(
                    f"Could not place implemented move {move_name} "
                    "without removing a Pokemon's only same-type move"
                )

            pokemon_index, slot_index = replacement
            pokemon = pokemon_list[pokemon_index]
            old_move_name = pokemon["moves"][slot_index]

            pokemon["moves"][slot_index] = move_name
            assignment_counts[old_move_name] -= 1
            assignment_counts[move_name] += 1
            progress_made = True

        if not progress_made:
            break

    remaining = [
        move_name
        for move_name in move_data_by_name
        if assignment_counts[move_name] <= 0
    ]

    if remaining:
        raise ValueError(
            "Could not achieve complete move coverage. Missing: "
            f"{remaining}"
        )


def validate_movesets(pokemon_list, move_data_by_name, assignment_counts):
    legal_move_names = set(move_data_by_name)
    problems = []

    for pokemon in pokemon_list:
        name = pokemon.get("name", "UNKNOWN")
        assigned = pokemon.get("moves", [])

        if len(assigned) < MINIMUM_MOVE_COUNT:
            problems.append(f"{name} has fewer than four moves")

        if len(assigned[:DEFAULT_MOVE_COUNT]) != DEFAULT_MOVE_COUNT:
            problems.append(f"{name} does not have four default moves")

        invalid = [
            move_name
            for move_name in assigned
            if move_name not in legal_move_names
        ]

        if invalid:
            problems.append(f"{name} has invalid moves: {invalid}")

        if len(assigned) != len(set(assigned)):
            problems.append(f"{name} has duplicate moves")

        for pokemon_type in get_pokemon_types(pokemon):
            available_for_type = any(
                normalize_type(move_data.get("type", "")) == pokemon_type
                for move_data in move_data_by_name.values()
            )

            if (
                available_for_type
                and not pokemon_has_type_move(
                    pokemon,
                    pokemon_type,
                    move_data_by_name,
                )
            ):
                problems.append(
                    f"{name} has no implemented {pokemon_type} move"
                )

    missing_moves = [
        move_name
        for move_name in move_data_by_name
        if assignment_counts[move_name] <= 0
    ]

    if missing_moves:
        problems.append(f"Unassigned moves: {missing_moves}")

    if problems:
        raise ValueError("\n".join(problems))


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Rebuild every Pokemon's first four moves using only "
            "pkmn_moves.json, represent each Pokemon type when possible, "
            "and ensure every implemented move appears in at least one "
            "default moveset."
        )
    )

    parser.add_argument("--stats", default="pkmn_stats.json")
    parser.add_argument("--moves", default="pkmn_moves.json")
    parser.add_argument("--output", default="pkmn_stats.json")
    args = parser.parse_args()

    stats_path = find_existing_path(args.stats)
    moves_path = find_existing_path(args.moves)

    output_path = (
        stats_path.parent / args.output
        if Path(args.output).parent == Path(".")
        else Path(args.output)
    )

    stats_data = load_json(stats_path)
    moves_data = load_json(moves_path)

    pokemon_list = stats_data.get("pokemon")
    move_data_by_name = moves_data.get("moves")

    if not isinstance(pokemon_list, list) or not pokemon_list:
        raise ValueError(
            f"{stats_path} must contain a non-empty 'pokemon' list"
        )

    if not isinstance(move_data_by_name, dict) or len(move_data_by_name) < 4:
        raise ValueError(
            f"{moves_path} must contain at least four implemented moves"
        )

    assignment_counts = build_initial_movesets(
        pokemon_list,
        move_data_by_name,
    )

    ensure_global_move_coverage(
        pokemon_list,
        move_data_by_name,
        assignment_counts,
    )

    validate_movesets(
        pokemon_list,
        move_data_by_name,
        assignment_counts,
    )

    atomic_write_json(output_path, stats_data)

    total_assignments = sum(
        len(pokemon.get("moves", []))
        for pokemon in pokemon_list
    )

    same_type_assignments = 0

    for pokemon in pokemon_list:
        pokemon_types = set(get_pokemon_types(pokemon))

        for move_name in pokemon.get("moves", []):
            move_type = normalize_type(
                move_data_by_name[move_name].get("type", "")
            )

            if move_type in pokemon_types:
                same_type_assignments += 1

    poison_pokemon = [
        pokemon
        for pokemon in pokemon_list
        if "poison" in get_pokemon_types(pokemon)
    ]

    poison_with_poison_move = [
        pokemon
        for pokemon in poison_pokemon
        if pokemon_has_type_move(
            pokemon,
            "poison",
            move_data_by_name,
        )
    ]

    print(f"Stats source: {stats_path}")
    print(f"Moves source: {moves_path}")
    print(f"Output: {output_path}")
    print(f"Pokemon processed: {len(pokemon_list)}")
    print(f"Implemented moves: {len(move_data_by_name)}")
    print(f"Default move assignments: {total_assignments}")
    print(f"Same-type assignments: {same_type_assignments}")
    print(
        "Poison-type Pokemon with a Poison move: "
        f"{len(poison_with_poison_move)}/{len(poison_pokemon)}"
    )
    print("Every Pokemon has four unique implemented default moves.")
    print("Each Pokemon type is represented when an implemented move exists.")
    print("Every implemented move appears in at least one default moveset.")


if __name__ == "__main__":
    main()
