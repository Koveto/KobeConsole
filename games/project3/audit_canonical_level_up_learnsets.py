import argparse
import copy
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path


POKEAPI_POKEMON_URL = (
    "https://pokeapi.co/api/v2/pokemon/{slug}/"
)


#
# Project names that cannot be converted to the correct PokéAPI
# Pokémon entity through ordinary slug normalization.
#
# Project-local Pokédex numbers are intentionally not used.
#

#
# Temporary noncanonical moves.
#
# These Pokemon have no implemented canonical level-up
# moves yet. Tackle keeps them usable until their
# signature mechanics are implemented.
#

TEMPORARY_MOVE_EXCEPTIONS = {
    "Abra": ["Tackle"],
    "Ditto": ["Tackle"],
    "Unown": ["Tackle"],
    "Smeargle": ["Tackle"]
}

POKEMON_NAME_ALIASES = {
    "NidoranF": "nidoran-f",
    "NidoranM": "nidoran-m",

    "Lantern": "lanturn",
    "Deliberd": "delibird",

    "Mr. Mime": "mr-mime",
    "Farfetchd": "farfetchd",

    "Castform": "castform",
    "CastformSun": "castform-sunny",
    "CastformRain": "castform-rainy",
    "CastformH": "castform-snowy",

    "Deoxys": "deoxys-normal",
    "DeoxysAtk": "deoxys-attack",
    "DeoxysDef": "deoxys-defense",
    "DeoxysSpd": "deoxys-speed",
}


#
# PokéAPI move slugs that do not convert cleanly to the display
# names used by this project.
#
# The project move file remains authoritative. Automatic matching
# handles ordinary names. Add exceptions here only as needed.
#

MOVE_NAME_ALIASES = {
    "double-edge": "Double-Edge",
    "soft-boiled": "Soft-Boiled",
    "will-o-wisp": "Will-O-Wisp",
    "u-turn": "U-turn",
    "x-scissor": "X-Scissor",
}

#
# Preferred traditional turn-based learnset sources.
#
# The generator uses the first version group in this list for
# which the Pokemon has level-up data.
#
# Legends: Z-A and Legends: Arceus are intentionally excluded
# because their battle and move systems differ from the
# traditional turn-based games used by project3.
#

PREFERRED_VERSION_GROUPS = (
    "scarlet-violet",
    "brilliant-diamond-and-shining-pearl",
    "sword-shield",
    "ultra-sun-ultra-moon",
    "sun-moon",
    "omega-ruby-alpha-sapphire",
    "x-y",
    "black-2-white-2",
    "black-white",
    "heartgold-soulsilver",
    "platinum",
    "diamond-pearl",
    "emerald",
    "firered-leafgreen",
    "ruby-sapphire",
    "crystal",
    "gold-silver",
    "yellow",
    "red-blue"
)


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


def build_default_pokemon_slug(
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

    slug = re.sub(
        r"-+",
        "-",
        slug
    )

    return slug.strip(
        "-"
    )


def get_pokemon_slug(
    project_name
):

    if project_name in POKEMON_NAME_ALIASES:

        return (
            POKEMON_NAME_ALIASES[
                project_name
            ]
        )

    return (
        build_default_pokemon_slug(
            project_name
        )
    )


def normalize_name_key(
    value
):

    value = str(
        value
    ).strip().lower()

    value = value.replace(
        "é",
        "e"
    )

    return re.sub(
        r"[^a-z0-9]",
        "",
        value
    )


def build_project_move_lookup(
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

    lookup = {}

    collisions = {}

    for move_name in moves:

        normalized_key = (
            normalize_name_key(
                move_name
            )
        )

        if normalized_key in lookup:

            collisions.setdefault(
                normalized_key,
                [
                    lookup[
                        normalized_key
                    ]
                ]
            ).append(
                move_name
            )

            continue

        lookup[
            normalized_key
        ] = move_name

    return (
        lookup,
        collisions
    )


def match_project_move_name(
    pokeapi_move_slug,
    project_move_lookup
):

    if pokeapi_move_slug in MOVE_NAME_ALIASES:

        alias_name = (
            MOVE_NAME_ALIASES[
                pokeapi_move_slug
            ]
        )

        alias_key = (
            normalize_name_key(
                alias_name
            )
        )

        if alias_key in project_move_lookup:

            return (
                project_move_lookup[
                    alias_key
                ]
            )

    normalized_key = (
        normalize_name_key(
            pokeapi_move_slug
        )
    )

    return project_move_lookup.get(
        normalized_key
    )


def download_json(
    url,
    timeout=30
):

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "project3-canonical-learnset-audit/1.0"
            ),
            "Accept": "application/json",
        }
    )

    with urllib.request.urlopen(
        request,
        timeout=timeout
    ) as response:

        return json.load(
            response
        )


def extract_level_up_records_by_version_group(
    pokemon_data
):

    version_group_records = {}

    moves = pokemon_data.get(
        "moves",
        []
    )

    if not isinstance(
        moves,
        list
    ):

        return version_group_records

    for move_entry in moves:

        if not isinstance(
            move_entry,
            dict
        ):

            continue

        move_resource = (
            move_entry.get(
                "move",
                {}
            )
        )

        move_slug = str(
            move_resource.get(
                "name",
                ""
            )
        ).strip().lower()

        if move_slug == "":

            continue

        version_details = (
            move_entry.get(
                "version_group_details",
                []
            )
        )

        if not isinstance(
            version_details,
            list
        ):

            continue

        for detail in version_details:

            if not isinstance(
                detail,
                dict
            ):

                continue

            learn_method = (
                detail.get(
                    "move_learn_method",
                    {}
                )
            )

            learn_method_name = str(
                learn_method.get(
                    "name",
                    ""
                )
            ).strip().lower()

            if learn_method_name != "level-up":

                continue

            version_group = (
                detail.get(
                    "version_group",
                    {}
                )
            )

            version_group_name = str(
                version_group.get(
                    "name",
                    ""
                )
            ).strip().lower()

            version_group_url = str(
                version_group.get(
                    "url",
                    ""
                )
            ).strip()

            if version_group_name == "":

                continue

            try:

                level = int(
                    detail.get(
                        "level_learned_at",
                        0
                    )
                )

            except (
                TypeError,
                ValueError
            ):

                level = 0

            try:

                order = int(
                    detail.get(
                        "order",
                        0
                    )
                )

            except (
                TypeError,
                ValueError
            ):

                order = 0

            version_group_records.setdefault(
                version_group_name,
                {
                    "version_group": (
                        version_group_name
                    ),
                    "version_group_url": (
                        version_group_url
                    ),
                    "moves": []
                }
            )

            version_group_records[
                version_group_name
            ][
                "moves"
            ].append(
                {
                    "move_slug": move_slug,
                    "level": max(
                        0,
                        level
                    ),
                    "order": max(
                        0,
                        order
                    )
                }
            )

    for version_record in (
        version_group_records.values()
    ):

        deduplicated = {}

        for move_record in version_record[
            "moves"
        ]:

            move_slug = (
                move_record[
                    "move_slug"
                ]
            )

            current_record = (
                deduplicated.get(
                    move_slug
                )
            )

            if current_record is None:

                deduplicated[
                    move_slug
                ] = move_record

                continue

            current_sort_key = (
                current_record[
                    "level"
                ],
                current_record[
                    "order"
                ]
            )

            new_sort_key = (
                move_record[
                    "level"
                ],
                move_record[
                    "order"
                ]
            )

            if new_sort_key < current_sort_key:

                deduplicated[
                    move_slug
                ] = move_record

        version_record[
            "moves"
        ] = sorted(
            deduplicated.values(),
            key=lambda record: (
                record[
                    "level"
                ],
                record[
                    "order"
                ],
                record[
                    "move_slug"
                ]
            )
        )

    return version_group_records


def get_version_group_numeric_id(
    version_group_record
):

    url = str(
        version_group_record.get(
            "version_group_url",
            ""
        )
    ).rstrip(
        "/"
    )

    if url:

        final_segment = (
            url.split(
                "/"
            )[
                -1
            ]
        )

        try:

            return int(
                final_segment
            )

        except (
            TypeError,
            ValueError
        ):

            pass

    return -1


def choose_latest_level_up_version_group(
    version_group_records
):

    if not isinstance(
        version_group_records,
        dict
    ):

        return None

    #
    # Prefer the newest traditional turn-based version group for
    # which this Pokemon has at least one level-up move.
    #

    for version_group_name in (
        PREFERRED_VERSION_GROUPS
    ):

        version_record = (
            version_group_records.get(
                version_group_name
            )
        )

        if not isinstance(
            version_record,
            dict
        ):

            continue

        moves = (
            version_record.get(
                "moves",
                []
            )
        )

        if (
            isinstance(
                moves,
                list
            )
            and
            len(
                moves
            )
            > 0
        ):

            selected_record = copy.deepcopy(
                version_record
            )

            selected_record[
                "selection_method"
            ] = (
                "PREFERRED_TRADITIONAL_VERSION_GROUP"
            )

            return selected_record

    #
    # Do not silently use a Legends learnset or an arbitrary
    # version-group ID when no traditional source exists.
    #
    # Returning None places the Pokemon in the manual-review
    # section of the audit.
    #

    return None


def refresh_cache(
    pokemon_list,
    cache_path,
    request_delay
):

    existing_cache = {}

    if cache_path.exists():

        existing_data = load_json(
            cache_path
        )

        existing_cache = (
            existing_data.get(
                "pokemon",
                {}
            )
        )

        if not isinstance(
            existing_cache,
            dict
        ):

            existing_cache = {}

    refreshed_cache = {}

    failures = []

    total_count = len(
        pokemon_list
    )

    for position, pokemon in enumerate(
        pokemon_list,
        start=1
    ):

        project_name = str(
            pokemon.get(
                "name",
                ""
            )
        ).strip()

        slug = get_pokemon_slug(
            project_name
        )


        print(
            (
                f"[{position}/{total_count}] "
                f"{project_name} -> {slug}"
            )
        )

        url = (
            POKEAPI_POKEMON_URL.format(
                slug=slug
            )
        )

        try:

            pokemon_data = (
                download_json(
                    url
                )
            )

            types = [
                str(
                    type_entry.get(
                        "type",
                        {}
                    ).get(
                        "name",
                        ""
                    )
                ).strip().lower()
                for type_entry
                in pokemon_data.get(
                    "types",
                    []
                )
                if isinstance(
                    type_entry,
                    dict
                )
            ]

            version_groups = (
                extract_level_up_records_by_version_group(
                    pokemon_data
                )
            )

            refreshed_cache[
                project_name
            ] = {
                "project_name": project_name,
                "project_no": pokemon.get(
                    "no"
                ),
                "pokeapi_slug": slug,
                "pokeapi_id": pokemon_data.get(
                    "id"
                ),
                "pokeapi_name": pokemon_data.get(
                    "name"
                ),
                "pokeapi_types": types,
                "version_groups": (
                    version_groups
                )
            }

        except (
            urllib.error.HTTPError,
            urllib.error.URLError,
            TimeoutError,
            json.JSONDecodeError,
            OSError
        ) as error:

            print(
                f"  FAILED: {error}"
            )

            failures.append(
                {
                    "project_name": (
                        project_name
                    ),
                    "pokeapi_slug": slug,
                    "error": str(
                        error
                    )
                }
            )

            if project_name in existing_cache:

                print(
                    "  Using existing cached record."
                )

                refreshed_cache[
                    project_name
                ] = (
                    existing_cache[
                        project_name
                    ]
                )

        if request_delay > 0:

            time.sleep(
                request_delay
            )

    cache_data = {
        "source": "PokeAPI",
        "endpoint_template": (
            POKEAPI_POKEMON_URL
        ),
        "pokemon_count": len(
            refreshed_cache
        ),
        "failures": failures,
        "pokemon": refreshed_cache
    }

    write_json(
        cache_path,
        cache_data
    )

    return cache_data


def build_audit_outputs(
    stats_data,
    move_data,
    cache_data
):

    pokemon_list = stats_data.get(
        "pokemon"
    )

    if not isinstance(
        pokemon_list,
        list
    ):

        raise ValueError(
            (
                "pkmn_stats.json must contain "
                "a top-level 'pokemon' list"
            )
        )

    (
        project_move_lookup,
        move_name_collisions
    ) = build_project_move_lookup(
        move_data
    )

    cached_pokemon = cache_data.get(
        "pokemon",
        {}
    )

    if not isinstance(
        cached_pokemon,
        dict
    ):

        raise ValueError(
            (
                "Canonical cache must contain "
                "a top-level 'pokemon' object"
            )
        )

    preview_data = copy.deepcopy(
        stats_data
    )

    preview_pokemon_list = (
        preview_data[
            "pokemon"
        ]
    )

    audit_records = []

    unmatched_pokemon = []

    type_mismatches = []

    fewer_than_four = []

    all_unimplemented_move_occurrences = {}

    implemented_assignment_count = 0

    for list_index, pokemon in enumerate(
        pokemon_list
    ):

        if not isinstance(
            pokemon,
            dict
        ):

            continue

        project_name = str(
            pokemon.get(
                "name",
                ""
            )
        ).strip()

        cache_record = (
            cached_pokemon.get(
                project_name
            )
        )

        if not isinstance(
            cache_record,
            dict
        ):

            unmatched_pokemon.append(
                {
                    "project_name": project_name,
                    "project_no": pokemon.get(
                        "no"
                    ),
                    "reason": (
                        "No cached PokéAPI match"
                    )
                }
            )

            continue

        project_types = {
            str(
                type_name
            ).strip().lower()
            for type_name
            in pokemon.get(
                "types",
                []
            )
        }

        pokeapi_types = {
            str(
                type_name
            ).strip().lower()
            for type_name
            in cache_record.get(
                "pokeapi_types",
                []
            )
        }

        type_match = (
            project_types
            == pokeapi_types
        )

        if not type_match:

            type_mismatches.append(
                {
                    "project_name": project_name,
                    "project_types": sorted(
                        project_types
                    ),
                    "pokeapi_slug": (
                        cache_record.get(
                            "pokeapi_slug"
                        )
                    ),
                    "pokeapi_types": sorted(
                        pokeapi_types
                    )
                }
            )

        version_group_records = (
            cache_record.get(
                "version_groups",
                {}
            )
        )

        if not isinstance(
            version_group_records,
            dict
        ):

            version_group_records = {}

        selected_version_group = (
            choose_latest_level_up_version_group(
                version_group_records
            )
        )

        if selected_version_group is None:

            unmatched_pokemon.append(
                {
                    "project_name": project_name,
                    "project_no": pokemon.get(
                        "no"
                    ),
                    "reason": (
                        "No level-up version group "
                        "was available"
                    )
                }
            )

            continue

        implemented_moves = []

        implemented_records = []

        unimplemented_records = []

        for move_record in (
            selected_version_group.get(
                "moves",
                []
            )
        ):

            move_slug = (
                move_record[
                    "move_slug"
                ]
            )

            project_move_name = (
                match_project_move_name(
                    move_slug,
                    project_move_lookup
                )
            )

            output_record = {
                "level": move_record[
                    "level"
                ],
                "order": move_record[
                    "order"
                ],
                "move_slug": move_slug
            }

            if project_move_name is None:

                unimplemented_records.append(
                    output_record
                )

                all_unimplemented_move_occurrences.setdefault(
                    move_slug,
                    []
                ).append(
                    {
                        "project_name": (
                            project_name
                        ),
                        "level": (
                            move_record[
                                "level"
                            ]
                        ),
                        "version_group": (
                            selected_version_group[
                                "version_group"
                            ]
                        )
                    }
                )

                continue

            output_record[
                "project_move_name"
            ] = project_move_name

            implemented_records.append(
                output_record
            )

            if (
                project_move_name
                not in implemented_moves
            ):

                implemented_moves.append(
                    project_move_name
                )

                #
        # Apply explicitly documented temporary exceptions
        # only when no implemented canonical moves exist.
        #

        temporary_moves = []

        if len(implemented_moves) == 0:

            for fallback_name in (
                TEMPORARY_MOVE_EXCEPTIONS.get(
                    project_name,
                    []
                )
            ):

                fallback_key = (
                    normalize_name_key(
                        fallback_name
                    )
                )

                resolved_name = (
                    project_move_lookup.get(
                        fallback_key
                    )
                )

                if resolved_name is None:

                    raise ValueError(
                        (
                            f"Temporary move "
                            f"{fallback_name} "
                            f"is not implemented"
                        )
                    )

                if resolved_name not in implemented_moves:

                    implemented_moves.append(
                        resolved_name
                    )

                    temporary_moves.append(
                        resolved_name
                    )
        preview_pokemon_list[
            list_index
        ][
            "moves"
        ] = implemented_moves

        implemented_assignment_count += len(
            implemented_moves
        )

        if len(
            implemented_moves
        ) < 4:

            fewer_than_four.append(
                {
                    "project_name": project_name,
                    "project_no": pokemon.get(
                        "no"
                    ),
                    "version_group": (
                        selected_version_group[
                            "version_group"
                        ]
                    ),
                    "implemented_move_count": len(
                        implemented_moves
                    ),
                    "implemented_moves": (
                        implemented_moves
                    )
                }
            )

        audit_records.append(
            {
                "project_name": project_name,
                "project_no": pokemon.get(
                    "no"
                ),
                "pokeapi_slug": (
                    cache_record.get(
                        "pokeapi_slug"
                    )
                ),
                "type_match": type_match,
                "selected_version_group": (
                    selected_version_group[
                        "version_group"
                    ]
                ),
                "implemented_moves": (
                    implemented_records
                ),
                "unimplemented_moves": (
                    unimplemented_records
                ),
                "temporary_noncanonical_moves": (
                    temporary_moves
                ),
            }
        )

    audit_summary = {
        "pokemon_in_stats": len(
            pokemon_list
        ),
        "pokemon_audited": len(
            audit_records
        ),
        "pokemon_unmatched": len(
            unmatched_pokemon
        ),
        "type_mismatches": len(
            type_mismatches
        ),
        "implemented_move_assignments": (
            implemented_assignment_count
        ),
        "unique_unimplemented_moves": len(
            all_unimplemented_move_occurrences
        ),
        "pokemon_with_fewer_than_four": len(
            fewer_than_four
        ),
        "project_move_name_collisions": (
            move_name_collisions
        )
    }

    audit_data = {
        "summary": audit_summary,
        "pokemon": audit_records,
        "unmatched_pokemon": unmatched_pokemon,
        "type_mismatches": type_mismatches,
        "pokemon_with_fewer_than_four": (
            fewer_than_four
        )
    }

    return (
        preview_data,
        audit_data,
        all_unimplemented_move_occurrences
    )


def display_move_slug(
    move_slug
):

    if move_slug in MOVE_NAME_ALIASES:

        return (
            MOVE_NAME_ALIASES[
                move_slug
            ]
        )

    words = str(
        move_slug
    ).split(
        "-"
    )

    return " ".join(
        word.capitalize()
        for word
        in words
    )


def write_markdown_report(
    path,
    audit_data,
    unimplemented_occurrences
):

    summary = (
        audit_data[
            "summary"
        ]
    )

    lines = [
        "# Canonical Level-Up Learnset Audit",
        "",
        (
            "This report was generated without modifying "
            "`pkmn_stats.json`."
        ),
        "",
        "## Summary",
        "",
        (
            f"- Pokémon in project data: "
            f"{summary['pokemon_in_stats']}"
        ),
        (
            f"- Pokémon successfully audited: "
            f"{summary['pokemon_audited']}"
        ),
        (
            f"- Unmatched Pokémon: "
            f"{summary['pokemon_unmatched']}"
        ),
        (
            f"- Type mismatches requiring review: "
            f"{summary['type_mismatches']}"
        ),
        (
            f"- Implemented canonical move assignments: "
            f"{summary['implemented_move_assignments']}"
        ),
        (
            f"- Unique unimplemented canonical moves: "
            f"{summary['unique_unimplemented_moves']}"
        ),
        (
            f"- Pokémon with fewer than four implemented "
            f"canonical moves: "
            f"{summary['pokemon_with_fewer_than_four']}"
        ),
        "",
        "## Unmatched Pokémon",
        ""
    ]

    unmatched_pokemon = (
        audit_data.get(
            "unmatched_pokemon",
            []
        )
    )

    if len(
        unmatched_pokemon
    ) == 0:

        lines.append(
            "- None"
        )

    else:

        for record in unmatched_pokemon:

            lines.append(
                (
                    f"- {record['project_name']} "
                    f"(project no. "
                    f"{record.get('project_no')}): "
                    f"{record['reason']}"
                )
            )

    lines.extend(
        [
            "",
            "## Type Mismatches",
            ""
        ]
    )

    type_mismatches = (
        audit_data.get(
            "type_mismatches",
            []
        )
    )

    if len(
        type_mismatches
    ) == 0:

        lines.append(
            "- None"
        )

    else:

        for record in type_mismatches:

            lines.append(
                (
                    f"- {record['project_name']}: "
                    f"project types "
                    f"{', '.join(record['project_types'])}; "
                    f"PokéAPI `{record['pokeapi_slug']}` "
                    f"types "
                    f"{', '.join(record['pokeapi_types'])}"
                )
            )

    lines.extend(
        [
            "",
            "## Unimplemented Canonical Level-Up Moves",
            ""
        ]
    )

    if len(
        unimplemented_occurrences
    ) == 0:

        lines.append(
            "- None"
        )

    else:

        ordered_move_slugs = sorted(
            unimplemented_occurrences,
            key=lambda slug: (
                display_move_slug(
                    slug
                ).lower()
            )
        )

        for move_slug in ordered_move_slugs:

            occurrences = (
                unimplemented_occurrences[
                    move_slug
                ]
            )

            lines.append(
                (
                    f"### "
                    f"{display_move_slug(move_slug)}"
                )
            )

            lines.append(
                ""
            )

            pokemon_names = sorted(
                {
                    occurrence[
                        "project_name"
                    ]
                    for occurrence
                    in occurrences
                }
            )

            lines.append(
                (
                    f"- PokéAPI slug: "
                    f"`{move_slug}`"
                )
            )

            lines.append(
                (
                    f"- Pokémon count: "
                    f"{len(pokemon_names)}"
                )
            )

            lines.append(
                (
                    f"- Pokémon: "
                    f"{', '.join(pokemon_names)}"
                )
            )

            lines.append(
                ""
            )

    lines.extend(
        [
            (
                "## Pokémon With Fewer Than Four "
                "Implemented Canonical Moves"
            ),
            ""
        ]
    )

    fewer_than_four = (
        audit_data.get(
            "pokemon_with_fewer_than_four",
            []
        )
    )

    if len(
        fewer_than_four
    ) == 0:

        lines.append(
            "- None"
        )

    else:

        for record in fewer_than_four:

            moves = (
                record[
                    "implemented_moves"
                ]
            )

            if len(
                moves
            ) == 0:

                move_text = "None"

            else:

                move_text = ", ".join(
                    moves
                )

            lines.append(
                (
                    f"- {record['project_name']} "
                    f"({record['version_group']}): "
                    f"{record['implemented_move_count']} "
                    f"implemented moves"
                    f" - {move_text}"
                )
            )

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with path.open(
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            "\n".join(
                lines
            )
        )

        file.write(
            "\n"
        )


def main():

    parser = argparse.ArgumentParser(
        description=(
            "Audit project Pokemon against their latest "
            "available PokéAPI level-up learnsets without "
            "modifying active game data."
        )
    )

    parser.add_argument(
        "--stats",
        default="pkmn_stats.json"
    )

    parser.add_argument(
        "--moves",
        default="pkmn_moves.json"
    )

    parser.add_argument(
        "--cache",
        default="canonical_learnset_cache.json"
    )

    parser.add_argument(
        "--preview",
        default="pkmn_stats_canonical_preview.json"
    )

    parser.add_argument(
        "--audit-json",
        default="canonical_learnset_audit.json"
    )

    parser.add_argument(
        "--report",
        default=(
            "unimplemented_canonical_level_up_moves.md"
        )
    )

    parser.add_argument(
        "--refresh-cache",
        action="store_true"
    )

    parser.add_argument(
        "--request-delay",
        type=float,
        default=0.05
    )

    args = parser.parse_args()

    stats_path = find_existing_path(
        args.stats
    )

    moves_path = find_existing_path(
        args.moves
    )

    data_directory = (
        stats_path.parent
    )

    cache_path = (
        data_directory
        / args.cache
    )

    preview_path = (
        data_directory
        / args.preview
    )

    audit_json_path = (
        data_directory
        / args.audit_json
    )

    report_path = (
        data_directory
        / args.report
    )

    stats_data = load_json(
        stats_path
    )

    move_data = load_json(
        moves_path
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

    if args.refresh_cache:

        cache_data = refresh_cache(
            pokemon_list=(
                pokemon_list
            ),
            cache_path=(
                cache_path
            ),
            request_delay=max(
                0.0,
                args.request_delay
            )
        )

    else:

        if not cache_path.exists():

            raise FileNotFoundError(
                (
                    f"Cache not found: {cache_path}\n"
                    "Run this first:\n"
                    "python "
                    "audit_canonical_level_up_learnsets.py "
                    "--refresh-cache"
                )
            )

        cache_data = load_json(
            cache_path
        )

    (
        preview_data,
        audit_data,
        unimplemented_occurrences
    ) = build_audit_outputs(
        stats_data=stats_data,
        move_data=move_data,
        cache_data=cache_data
    )

    write_json(
        preview_path,
        preview_data
    )

    write_json(
        audit_json_path,
        audit_data
    )

    write_markdown_report(
        path=report_path,
        audit_data=audit_data,
        unimplemented_occurrences=(
            unimplemented_occurrences
        )
    )

    summary = (
        audit_data[
            "summary"
        ]
    )

    print()
    print(
        "CANONICAL LEVEL-UP AUDIT COMPLETE"
    )

    print(
        (
            f"Pokemon in project data: "
            f"{summary['pokemon_in_stats']}"
        )
    )

    print(
        (
            f"Pokemon successfully audited: "
            f"{summary['pokemon_audited']}"
        )
    )

    print(
        (
            f"Unmatched Pokemon: "
            f"{summary['pokemon_unmatched']}"
        )
    )

    print(
        (
            f"Type mismatches: "
            f"{summary['type_mismatches']}"
        )
    )

    print(
        (
            f"Implemented move assignments: "
            f"{summary['implemented_move_assignments']}"
        )
    )

    print(
        (
            f"Unique unimplemented moves: "
            f"{summary['unique_unimplemented_moves']}"
        )
    )

    print(
        (
            "Pokemon with fewer than four "
            "implemented moves: "
            f"{summary['pokemon_with_fewer_than_four']}"
        )
    )

    print()
    print(
        f"Cache: {cache_path}"
    )

    print(
        f"Preview: {preview_path}"
    )

    print(
        f"Audit JSON: {audit_json_path}"
    )

    print(
        f"Markdown report: {report_path}"
    )

    print()
    print(
        (
            "Active pkmn_stats.json was not modified."
        )
    )


if __name__ == "__main__":

    main()