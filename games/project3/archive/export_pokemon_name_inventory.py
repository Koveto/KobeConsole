import argparse
import json
import re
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


def build_default_slug(
    name
):

    slug = str(
        name
    ).strip().lower()

    replacements = {
        "♀": "-f",
        "♂": "-m",
        "é": "e",
        "’": "",
        "'": "",
        ".": "",
        ":": "",
    }

    for old_text, new_text in replacements.items():

        slug = slug.replace(
            old_text,
            new_text
        )

    slug = re.sub(
        r"[^a-z0-9]+",
        "-",
        slug
    )

    slug = slug.strip(
        "-"
    )

    slug = re.sub(
        r"-+",
        "-",
        slug
    )

    return slug


def main():

    parser = argparse.ArgumentParser(
        description=(
            "Export the project Pokemon names and proposed "
            "PokéAPI slugs without changing game data."
        )
    )

    parser.add_argument(
        "--stats",
        default="pkmn_stats.json"
    )

    parser.add_argument(
        "--output",
        default="pokemon_name_inventory.json"
    )

    args = parser.parse_args()

    stats_path = find_existing_path(
        args.stats
    )

    stats_data = load_json(
        stats_path
    )

    pokemon_list = stats_data.get(
        "pokemon"
    )

    if not isinstance(
        pokemon_list,
        list
    ):

        raise ValueError(
            (
                f"{stats_path} must contain "
                "a top-level 'pokemon' list"
            )
        )

    inventory = []

    slug_counts = {}

    for list_index, pokemon in enumerate(
        pokemon_list
    ):

        if not isinstance(
            pokemon,
            dict
        ):

            continue

        pokemon_name = str(
            pokemon.get(
                "name",
                ""
            )
        ).strip()

        proposed_slug = (
            build_default_slug(
                pokemon_name
            )
        )

        slug_counts[
            proposed_slug
        ] = (
            slug_counts.get(
                proposed_slug,
                0
            )
            + 1
        )

        inventory.append(
            {
                "list_index": list_index,
                "project_no": pokemon.get(
                    "no"
                ),
                "project_name": pokemon_name,
                "project_types": pokemon.get(
                    "types",
                    []
                ),
                "proposed_pokeapi_slug": (
                    proposed_slug
                )
            }
        )

    collisions = [
        slug
        for slug, count
        in slug_counts.items()
        if count > 1
    ]

    output_path = (
        stats_path.parent
        / args.output
    )

    output_data = {
        "stats_source": str(
            stats_path
        ),
        "pokemon_count": len(
            inventory
        ),
        "slug_collisions": collisions,
        "pokemon": inventory
    }

    with output_path.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            output_data,
            file,
            indent=1,
            ensure_ascii=False
        )

        file.write(
            "\n"
        )

    print(
        f"Stats source: {stats_path}"
    )

    print(
        f"Pokemon entries: {len(inventory)}"
    )

    print(
        f"Proposed-slug collisions: {len(collisions)}"
    )

    print(
        f"Output: {output_path}"
    )

    if collisions:

        print(
            "Colliding slugs:"
        )

        for slug in collisions:

            print(
                f"- {slug}"
            )


if __name__ == "__main__":

    main()