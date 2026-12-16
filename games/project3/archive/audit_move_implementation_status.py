import json
from pathlib import Path


PROJECT_ROOT = Path(
    __file__
).resolve().parent

DATA_DIRECTORY = (
    PROJECT_ROOT
    / "data"
)

SOURCE_CANDIDATES = (
    PROJECT_ROOT
    / "pkmn_moves_1207.json",

    DATA_DIRECTORY
    / "pkmn_moves_1207.json"
)

GENERATED_PATH = (
    DATA_DIRECTORY
    / "pkmn_moves.json"
)

OUTPUT_PATH = (
    DATA_DIRECTORY
    / "move_implementation_status.md"
)


def find_source_path():

    for path in SOURCE_CANDIDATES:

        if path.exists():

            return path

    checked_paths = "\n".join(
        str(
            path
        )
        for path
        in SOURCE_CANDIDATES
    )

    raise FileNotFoundError(
        (
            "Could not find pkmn_moves_1207.json.\n"
            "Checked:\n"
            f"{checked_paths}"
        )
    )


def load_move_object(
    path
):

    with path.open(
        "r",
        encoding="utf-8"
    ) as file:

        data = json.load(
            file
        )

    moves = data.get(
        "moves"
    )

    if isinstance(
        moves,
        dict
    ):

        return moves

    #
    # Accommodate a source file whose move dictionary itself is
    # the top-level object.
    #

    if isinstance(
        data,
        dict
    ):

        return data

    raise ValueError(
        (
            f"{path} does not contain "
            "a usable move object"
        )
    )


def has_structured_mechanics(
    move_data
):

    if not isinstance(
        move_data,
        dict
    ):

        return False

    effects = move_data.get(
        "effects"
    )

    if (
        isinstance(
            effects,
            list
        )
        and
        len(
            effects
        )
        > 0
    ):

        return True

    metadata_fields = (
        "priority",
        "critical_stage",
        "always_critical",
        "thaws_user_if_frozen"
    )

    return any(
        field_name in move_data
        for field_name
        in metadata_fields
    )


def get_effect_summary(
    move_data
):

    effects = move_data.get(
        "effects",
        []
    )

    if not isinstance(
        effects,
        list
    ):

        effects = []

    summaries = []

    for effect in effects:

        if not isinstance(
            effect,
            dict
        ):

            continue

        effect_type = str(
            effect.get(
                "effect",
                ""
            )
        ).strip().upper()

        target = str(
            effect.get(
                "target",
                ""
            )
        ).strip().upper()

        chance = effect.get(
            "chance",
            100
        )

        if effect_type == "STAT_STAGE":

            stat = str(
                effect.get(
                    "stat",
                    ""
                )
            ).strip().upper()

            stages = effect.get(
                "stages",
                0
            )

            summaries.append(
                (
                    f"{chance}% "
                    f"{target} "
                    f"{stat} "
                    f"{stages:+}"
                )
            )

        elif effect_type == "STATUS":

            status = str(
                effect.get(
                    "status",
                    ""
                )
            ).strip().upper()

            summaries.append(
                (
                    f"{chance}% "
                    f"{target} "
                    f"{status}"
                )
            )

        elif effect_type:

            summaries.append(
                (
                    f"{chance}% "
                    f"{target} "
                    f"{effect_type}"
                )
            )

    if move_data.get(
        "critical_stage"
    ) not in (
        None,
        0
    ):

        summaries.append(
            (
                "critical_stage="
                f"{move_data['critical_stage']}"
            )
        )

    if move_data.get(
        "always_critical",
        False
    ):

        summaries.append(
            "always_critical"
        )

    if move_data.get(
        "thaws_user_if_frozen",
        False
    ):

        summaries.append(
            "thaws_user_if_frozen"
        )

    return "; ".join(
        summaries
    )


def main():

    source_path = find_source_path()

    if not GENERATED_PATH.exists():

        raise FileNotFoundError(
            (
                "Could not find generated move file:\n"
                f"{GENERATED_PATH}"
            )
        )

    source_moves = load_move_object(
        source_path
    )

    generated_moves = load_move_object(
        GENERATED_PATH
    )

    source_names = set(
        source_moves
    )

    generated_names = set(
        generated_moves
    )

    implemented_names = sorted(
        source_names.intersection(
            generated_names
        )
    )

    excluded_names = sorted(
        source_names.difference(
            generated_names
        )
    )

    generated_only_names = sorted(
        generated_names.difference(
            source_names
        )
    )

    structured_but_excluded = [
        move_name
        for move_name
        in excluded_names
        if has_structured_mechanics(
            source_moves[
                move_name
            ]
        )
    ]

    note_only_excluded = [
        move_name
        for move_name
        in excluded_names
        if not has_structured_mechanics(
            source_moves[
                move_name
            ]
        )
    ]

    requested_names = (
        "Moonblast",
        "Bubble Beam",
        "Leaf Blade",
        "Psychic",
        "String Shot",
        "Minimize",
        "Defense Curl",
        "Crabhammer",
        "Slash",
        "Aeroblast",
        "Cross Chop",
        "Blaze Kick",
        "Overheat"
    )

    lines = [
        "# Move Implementation Status",
        "",
        f"- Source file: `{source_path.name}`",
        f"- Generated file: `{GENERATED_PATH.name}`",
        f"- Source moves: {len(source_names)}",
        f"- Implemented/generated moves: {len(generated_names)}",
        f"- Source moves excluded: {len(excluded_names)}",
        (
            "- Excluded despite structured mechanics: "
            f"{len(structured_but_excluded)}"
        ),
        (
            "- Excluded with note-only mechanics: "
            f"{len(note_only_excluded)}"
        ),
        "",
        "## Requested Moves",
        ""
    ]

    for move_name in requested_names:

        if move_name in generated_moves:

            status = "IMPLEMENTED"

            source_data = source_moves.get(
                move_name,
                {}
            )

            generated_data = generated_moves[
                move_name
            ]

            summary = get_effect_summary(
                generated_data
            )

        elif move_name in source_moves:

            status = "NOT IMPLEMENTED"

            source_data = source_moves[
                move_name
            ]

            summary = get_effect_summary(
                source_data
            )

        else:

            status = "MISSING FROM SOURCE"

            source_data = {}

            summary = ""

        note = str(
            source_data.get(
                "note",
                ""
            )
        ).strip()

        lines.append(
            f"### {move_name}"
        )

        lines.append(
            ""
        )

        lines.append(
            f"- Status: **{status}**"
        )

        if note:

            lines.append(
                f"- Source note: `{note}`"
            )

        if summary:

            lines.append(
                f"- Structured mechanics: `{summary}`"
            )

        lines.append(
            ""
        )

    lines.extend(
        [
            "## Structured but Excluded",
            ""
        ]
    )

    if structured_but_excluded:

        for move_name in structured_but_excluded:

            move_data = (
                source_moves[
                    move_name
                ]
            )

            note = str(
                move_data.get(
                    "note",
                    ""
                )
            ).strip()

            effect_summary = (
                get_effect_summary(
                    move_data
                )
            )

            line = (
                f"- **{move_name}**"
            )

            if note:

                line += (
                    f" | note: `{note}`"
                )

            if effect_summary:

                line += (
                    f" | mechanics: "
                    f"`{effect_summary}`"
                )

            lines.append(
                line
            )

    else:

        lines.append(
            "- None"
        )

    lines.extend(
        [
            "",
            "## Note-Only Excluded",
            "",
            (
                "These moves exist in the source but have no "
                "structured effects or supported metadata."
            ),
            ""
        ]
    )

    for move_name in note_only_excluded:

        move_data = (
            source_moves[
                move_name
            ]
        )

        note = str(
            move_data.get(
                "note",
                ""
            )
        ).strip()

        lines.append(
            (
                f"- **{move_name}**"
                f" | `{note}`"
            )
        )

    lines.extend(
        [
            "",
            "## Generated-Only Moves",
            ""
        ]
    )

    if generated_only_names:

        for move_name in generated_only_names:

            lines.append(
                f"- {move_name}"
            )

    else:

        lines.append(
            "- None"
        )

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with OUTPUT_PATH.open(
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

    print(
        f"Source moves: {len(source_names)}"
    )

    print(
        (
            "Implemented/generated moves: "
            f"{len(generated_names)}"
        )
    )

    print(
        (
            "Source moves excluded: "
            f"{len(excluded_names)}"
        )
    )

    print(
        (
            "Structured but excluded: "
            f"{len(structured_but_excluded)}"
        )
    )

    print(
        (
            "Note-only excluded: "
            f"{len(note_only_excluded)}"
        )
    )

    print(
        f"Report: {OUTPUT_PATH}"
    )


if __name__ == "__main__":

    main()