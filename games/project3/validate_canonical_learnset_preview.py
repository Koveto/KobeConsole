import argparse
import json
from pathlib import Path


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
        project_directory
        / "data"
        / requested_path,

        project_directory
        / requested_path,

        Path.cwd()
        / "data"
        / requested_path,

        Path.cwd()
        / requested_path
    )

    checked_paths = []

    for candidate in candidates:

        candidate = candidate.resolve()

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


def load_json(
    path
):

    with path.open(
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(
            file
        )


def get_pokemon_list(
    data,
    source_name
):

    pokemon_list = data.get(
        "pokemon"
    )

    if not isinstance(
        pokemon_list,
        list
    ):

        raise ValueError(
            (
                f"{source_name} must contain "
                "a top-level 'pokemon' list"
            )
        )

    return pokemon_list


def get_implemented_move_names(
    move_data
):

    moves = move_data.get(
        "moves"
    )

    if not isinstance(
        moves,
        dict
    ):

        raise ValueError(
            (
                "pkmn_moves.json must contain "
                "a top-level 'moves' object"
            )
        )

    return set(
        moves.keys()
    )


def compare_non_move_data(
    active_pokemon,
    preview_pokemon
):

    active_without_moves = {
        key: value
        for key, value
        in active_pokemon.items()
        if key != "moves"
    }

    preview_without_moves = {
        key: value
        for key, value
        in preview_pokemon.items()
        if key != "moves"
    }

    return (
        active_without_moves
        == preview_without_moves
    )


def validate_preview(
    active_data,
    preview_data,
    move_data
):

    active_pokemon_list = (
        get_pokemon_list(
            active_data,
            "pkmn_stats.json"
        )
    )

    preview_pokemon_list = (
        get_pokemon_list(
            preview_data,
            (
                "pkmn_stats_canonical_"
                "preview.json"
            )
        )
    )

    implemented_move_names = (
        get_implemented_move_names(
            move_data
        )
    )

    errors = []
    warnings = []

    zero_move_pokemon = []
    one_move_pokemon = []
    two_move_pokemon = []
    three_move_pokemon = []
    four_or_more_move_pokemon = []

    invalid_move_references = []
    duplicate_move_references = []
    changed_non_move_data = []

    if (
        len(
            active_pokemon_list
        )
        != len(
            preview_pokemon_list
        )
    ):

        errors.append(
            (
                "Pokemon count differs: "
                f"active={len(active_pokemon_list)}, "
                f"preview={len(preview_pokemon_list)}"
            )
        )

    shared_count = min(
        len(
            active_pokemon_list
        ),
        len(
            preview_pokemon_list
        )
    )

    for list_index in range(
        shared_count
    ):

        active_pokemon = (
            active_pokemon_list[
                list_index
            ]
        )

        preview_pokemon = (
            preview_pokemon_list[
                list_index
            ]
        )

        if not isinstance(
            active_pokemon,
            dict
        ):

            errors.append(
                (
                    f"Active Pokemon entry "
                    f"{list_index} is not an object"
                )
            )

            continue

        if not isinstance(
            preview_pokemon,
            dict
        ):

            errors.append(
                (
                    f"Preview Pokemon entry "
                    f"{list_index} is not an object"
                )
            )

            continue

        active_name = str(
            active_pokemon.get(
                "name",
                ""
            )
        )

        preview_name = str(
            preview_pokemon.get(
                "name",
                ""
            )
        )

        active_number = (
            active_pokemon.get(
                "no"
            )
        )

        preview_number = (
            preview_pokemon.get(
                "no"
            )
        )

        if (
            active_name
            != preview_name
            or
            active_number
            != preview_number
        ):

            errors.append(
                (
                    f"Entry order or identity changed "
                    f"at list index {list_index}: "
                    f"active={active_number} "
                    f"{active_name}, "
                    f"preview={preview_number} "
                    f"{preview_name}"
                )
            )

            continue

        if not compare_non_move_data(
            active_pokemon,
            preview_pokemon
        ):

            changed_non_move_data.append(
                {
                    "list_index": list_index,
                    "project_no": (
                        preview_number
                    ),
                    "project_name": (
                        preview_name
                    )
                }
            )

        preview_moves = (
            preview_pokemon.get(
                "moves"
            )
        )

        if not isinstance(
            preview_moves,
            list
        ):

            errors.append(
                (
                    f"{preview_name} has a "
                    "non-list moves value"
                )
            )

            continue

        move_count = len(
            preview_moves
        )

        if move_count == 0:

            zero_move_pokemon.append(
                preview_name
            )

        elif move_count == 1:

            one_move_pokemon.append(
                preview_name
            )

        elif move_count == 2:

            two_move_pokemon.append(
                preview_name
            )

        elif move_count == 3:

            three_move_pokemon.append(
                preview_name
            )

        else:

            four_or_more_move_pokemon.append(
                preview_name
            )

        known_names = set()

        for move_name in preview_moves:

            if not isinstance(
                move_name,
                str
            ):

                invalid_move_references.append(
                    {
                        "pokemon": preview_name,
                        "move": move_name,
                        "reason": (
                            "Move name is not a string"
                        )
                    }
                )

                continue

            if (
                move_name
                not in implemented_move_names
            ):

                invalid_move_references.append(
                    {
                        "pokemon": preview_name,
                        "move": move_name,
                        "reason": (
                            "Move is not present in "
                            "pkmn_moves.json"
                        )
                    }
                )

            if move_name in known_names:

                duplicate_move_references.append(
                    {
                        "pokemon": preview_name,
                        "move": move_name
                    }
                )

            known_names.add(
                move_name
            )

    if changed_non_move_data:

        errors.append(
            (
                f"{len(changed_non_move_data)} "
                "Pokemon entries changed data "
                "outside the moves list"
            )
        )

    if invalid_move_references:

        errors.append(
            (
                f"{len(invalid_move_references)} "
                "invalid move references were found"
            )
        )

    if duplicate_move_references:

        errors.append(
            (
                f"{len(duplicate_move_references)} "
                "duplicate move references were found"
            )
        )

    if zero_move_pokemon:

        errors.append(
            (
                f"{len(zero_move_pokemon)} "
                "Pokemon have zero implemented "
                "canonical moves"
            )
        )

    if one_move_pokemon:

        warnings.append(
            (
                f"{len(one_move_pokemon)} "
                "Pokemon have one implemented "
                "canonical move"
            )
        )

    if two_move_pokemon:

        warnings.append(
            (
                f"{len(two_move_pokemon)} "
                "Pokemon have two implemented "
                "canonical moves"
            )
        )

    if three_move_pokemon:

        warnings.append(
            (
                f"{len(three_move_pokemon)} "
                "Pokemon have three implemented "
                "canonical moves"
            )
        )

    return {
        "valid": (
            len(
                errors
            )
            == 0
        ),
        "pokemon_count": len(
            preview_pokemon_list
        ),
        "errors": errors,
        "warnings": warnings,
        "zero_move_pokemon": (
            zero_move_pokemon
        ),
        "one_move_pokemon": (
            one_move_pokemon
        ),
        "two_move_pokemon": (
            two_move_pokemon
        ),
        "three_move_pokemon": (
            three_move_pokemon
        ),
        "four_or_more_move_pokemon": (
            four_or_more_move_pokemon
        ),
        "changed_non_move_data": (
            changed_non_move_data
        ),
        "invalid_move_references": (
            invalid_move_references
        ),
        "duplicate_move_references": (
            duplicate_move_references
        )
    }


def write_json(
    path,
    data
):

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with path.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=1,
            ensure_ascii=False
        )

        file.write(
            "\n"
        )


def main():

    parser = argparse.ArgumentParser(
        description=(
            "Validate the canonical Pokemon learnset "
            "preview without modifying game data."
        )
    )

    parser.add_argument(
        "--active",
        default="pkmn_stats.json"
    )

    parser.add_argument(
        "--preview",
        default=(
            "pkmn_stats_canonical_preview.json"
        )
    )

    parser.add_argument(
        "--moves",
        default="pkmn_moves.json"
    )

    parser.add_argument(
        "--report",
        default=(
            "canonical_learnset_validation.json"
        )
    )

    args = parser.parse_args()

    active_path = find_existing_path(
        args.active
    )

    preview_path = find_existing_path(
        args.preview
    )

    moves_path = find_existing_path(
        args.moves
    )

    active_data = load_json(
        active_path
    )

    preview_data = load_json(
        preview_path
    )

    move_data = load_json(
        moves_path
    )

    validation = validate_preview(
        active_data=active_data,
        preview_data=preview_data,
        move_data=move_data
    )

    report_path = (
        active_path.parent
        / args.report
    )

    write_json(
        report_path,
        validation
    )

    print(
        "CANONICAL LEARNSET PREVIEW VALIDATION"
    )

    print(
        (
            f"Pokemon entries: "
            f"{validation['pokemon_count']}"
        )
    )

    print(
        (
            "Pokemon with zero moves: "
            f"{len(validation['zero_move_pokemon'])}"
        )
    )

    print(
        (
            "Pokemon with one move: "
            f"{len(validation['one_move_pokemon'])}"
        )
    )

    print(
        (
            "Pokemon with two moves: "
            f"{len(validation['two_move_pokemon'])}"
        )
    )

    print(
        (
            "Pokemon with three moves: "
            f"{len(validation['three_move_pokemon'])}"
        )
    )

    print(
        (
            "Pokemon with four or more moves: "
            f"{len(validation['four_or_more_move_pokemon'])}"
        )
    )

    print(
        (
            "Changed non-move entries: "
            f"{len(validation['changed_non_move_data'])}"
        )
    )

    print(
        (
            "Invalid move references: "
            f"{len(validation['invalid_move_references'])}"
        )
    )

    print(
        (
            "Duplicate move references: "
            f"{len(validation['duplicate_move_references'])}"
        )
    )

    print()

    if validation[
        "warnings"
    ]:

        print(
            "WARNINGS"
        )

        for warning in validation[
            "warnings"
        ]:

            print(
                f"- {warning}"
            )

        print()

    if validation[
        "errors"
    ]:

        print(
            "ERRORS"
        )

        for error in validation[
            "errors"
        ]:

            print(
                f"- {error}"
            )

        print()

    if validation[
        "valid"
    ]:

        print(
            "RESULT: VALID"
        )

    else:

        print(
            "RESULT: INVALID"
        )

    print(
        f"Validation report: {report_path}"
    )

    print(
        "No active game data was modified."
    )


if __name__ == "__main__":

    main()