import argparse
import json
import math
import os
import shutil
import tempfile
from collections import Counter
from pathlib import Path


MINIMUM_MOVE_COUNT = 4


def find_existing_path(
    filename
):

    requested_path = Path(
        filename
    )

    if requested_path.is_absolute():

        return requested_path

    script_directory = Path(
        __file__
    ).resolve().parent

    project_directory = (
        script_directory
        if script_directory.name.lower()
        != "data"
        else script_directory.parent
    )

    candidates = (
        Path.cwd()
        / requested_path,

        Path.cwd()
        / "data"
        / requested_path,

        script_directory
        / requested_path,

        script_directory
        / "data"
        / requested_path,

        project_directory
        / requested_path,

        project_directory
        / "data"
        / requested_path
    )

    checked_paths = []

    for candidate in candidates:

        candidate = (
            candidate.resolve()
        )

        if candidate in checked_paths:

            continue

        checked_paths.append(
            candidate
        )

        if candidate.exists():

            return candidate

    checked_text = "\n".join(
        str(
            path
        )
        for path
        in checked_paths
    )

    raise FileNotFoundError(
        (
            f"Could not find {filename}.\n"
            "Checked:\n"
            f"{checked_text}"
        )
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


def pokemon_stats(pokemon):
    stats = pokemon.get("stats", {})
    return {
        "attack": float(stats.get("Atk", 0)),
        "special_attack": float(stats.get("SpAtk", 0)),
        "speed": float(stats.get("Spd", 0)),
        "defense": float(stats.get("Def", 0)),
        "special_defense": float(stats.get("SpDef", 0)),
    }


def move_fit_score(pokemon, move_name, move_data, assignment_counts):
    pokemon_types = {
        normalize_type(type_name)
        for type_name in pokemon.get("types", [])
    }
    move_type = normalize_type(move_data.get("type", ""))
    category = str(move_data.get("category", ""))
    stats = pokemon_stats(pokemon)

    score = 0.0

    # Strongly prefer same-type moves, but still permit coverage.
    if move_type in pokemon_types:
        score += 100.0

    if category == "Physical":
        score += stats["attack"] * 0.20
        score -= max(0.0, stats["special_attack"] - stats["attack"]) * 0.08
    elif category == "Special":
        score += stats["special_attack"] * 0.20
        score -= max(0.0, stats["attack"] - stats["special_attack"]) * 0.08
    elif category == "Status":
        score += 15.0
        score += stats["speed"] * 0.03

    # Prefer distributing moves instead of putting every move on the same few
    # species. This also helps guarantee complete move coverage.
    score -= assignment_counts[move_name] * 8.0

    # Stable tie breaker by species number is applied by the caller.
    return score


def choose_best_pokemon_for_move(pokemon_list, move_name, move_data, counts):
    ranked = sorted(
        range(len(pokemon_list)),
        key=lambda index: (
            -move_fit_score(
                pokemon_list[index],
                move_name,
                move_data,
                counts,
            ),
            int(pokemon_list[index].get("no", 999999)),
            str(pokemon_list[index].get("name", "")),
        ),
    )
    return ranked[0]


def choose_best_move_for_pokemon(pokemon, move_data_by_name, current_moves, counts):
    candidates = [
        move_name
        for move_name in move_data_by_name
        if move_name not in current_moves
    ]
    if not candidates:
        return None

    return max(
        candidates,
        key=lambda move_name: (
            move_fit_score(
                pokemon,
                move_name,
                move_data_by_name[move_name],
                counts,
            ),
            -counts[move_name],
            move_name,
        ),
    )


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Rebuild every Pokemon learnset using only pkmn_moves.json, "
            "guarantee at least four moves per Pokemon, and assign every "
            "implemented move to at least one Pokemon."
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

    if not stats_path.exists():
        raise FileNotFoundError(f"Stats file not found: {stats_path}")
    if not moves_path.exists():
        raise FileNotFoundError(f"Moves file not found: {moves_path}")

    stats_data = load_json(stats_path)
    moves_data = load_json(moves_path)

    pokemon_list = stats_data.get("pokemon")
    move_data_by_name = moves_data.get("moves")

    if not isinstance(pokemon_list, list) or not pokemon_list:
        raise ValueError(f"{stats_path} must contain a non-empty 'pokemon' list")
    if not isinstance(move_data_by_name, dict) or len(move_data_by_name) < 4:
        raise ValueError(f"{moves_path} must contain at least four moves")

    legal_move_names = set(move_data_by_name)
    assignment_counts = Counter()

    # Preserve currently assigned moves when they still exist in the newly
    # generated move file. Remove unsupported and duplicate names.
    for pokemon in pokemon_list:
        existing_moves = pokemon.get("moves", [])
        if not isinstance(existing_moves, list):
            existing_moves = []

        cleaned_moves = []
        seen = set()
        for move_name in existing_moves:
            if move_name not in legal_move_names or move_name in seen:
                continue
            cleaned_moves.append(move_name)
            seen.add(move_name)
            assignment_counts[move_name] += 1

        pokemon["moves"] = cleaned_moves

    # First guarantee that every implemented move appears on at least one
    # species. A learnset can exceed four moves; actual Pokemon still choose
    # at most four through Pokemon.normalize_moveset().
    for move_name, move_data in move_data_by_name.items():
        if assignment_counts[move_name] > 0:
            continue

        pokemon_index = choose_best_pokemon_for_move(
            pokemon_list,
            move_name,
            move_data,
            assignment_counts,
        )
        pokemon_list[pokemon_index]["moves"].append(move_name)
        assignment_counts[move_name] += 1

    # Then give every species at least four legal moves, preferring typing and
    # the better attacking category while spreading assignments.
    for pokemon in pokemon_list:
        while len(pokemon["moves"]) < MINIMUM_MOVE_COUNT:
            selected_move = choose_best_move_for_pokemon(
                pokemon,
                move_data_by_name,
                pokemon["moves"],
                assignment_counts,
            )
            if selected_move is None:
                raise ValueError(
                    f"Could not give {pokemon.get('name', 'UNKNOWN')} "
                    f"{MINIMUM_MOVE_COUNT} unique moves"
                )
            pokemon["moves"].append(selected_move)
            assignment_counts[selected_move] += 1

    # Final validation. Fail loudly rather than silently writing bad game data.
    problems = []
    for pokemon in pokemon_list:
        name = pokemon.get("name", "UNKNOWN")
        assigned = pokemon.get("moves", [])
        if len(assigned) < MINIMUM_MOVE_COUNT:
            problems.append(f"{name} has fewer than four moves")
        invalid = [move for move in assigned if move not in legal_move_names]
        if invalid:
            problems.append(f"{name} has invalid moves: {invalid}")
        if len(assigned) != len(set(assigned)):
            problems.append(f"{name} has duplicate moves")

    missing_moves = [
        move_name
        for move_name in move_data_by_name
        if assignment_counts[move_name] <= 0
    ]
    if missing_moves:
        problems.append(f"Unassigned moves: {missing_moves}")

    if problems:
        raise ValueError("\n".join(problems))

    atomic_write_json(output_path, stats_data)

    type_matched_assignments = 0
    total_assignments = 0
    for pokemon in pokemon_list:
        pokemon_types = {
            normalize_type(type_name)
            for type_name in pokemon.get("types", [])
        }
        for move_name in pokemon.get("moves", []):
            total_assignments += 1
            move_type = normalize_type(move_data_by_name[move_name].get("type", ""))
            if move_type in pokemon_types:
                type_matched_assignments += 1

    print(f"Pokemon processed: {len(pokemon_list)}")
    print(f"Implemented moves available: {len(move_data_by_name)}")
    print(f"Total learnset assignments: {total_assignments}")
    print(f"Same-type assignments: {type_matched_assignments}")
    print("Every Pokemon has at least four unique implemented moves.")
    print("Every implemented move is assigned to at least one Pokemon.")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()
