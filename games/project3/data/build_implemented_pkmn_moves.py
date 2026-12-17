import argparse
import copy
import json
import os
import shutil
import tempfile
from pathlib import Path


SUPPORTED_EFFECT_TYPES = {
    "STAT_STAGE",
    "STATUS",
    "CRITICAL_STAGE",
}

# Notes that are now represented by structured metadata/effects and are safe.
SUPPORTED_NOTE_TERMS = (
    "paralyze",
    "raise",
    "lower",
    "priority",
    "critical",
    "crit",
    "thaw",
)

# Mechanics that should remain out until their resolver behavior exists.
UNSUPPORTED_NOTE_TERMS = (
    "recoil",
    "flinch",
    "confus",
    "heal",
    "recover",
    "drain",
    "trap",
    "multi-hit",
    "multi hit",
    "2x.",
    "2-5",
    "ohko",
    "one-hit ko",
    "one hit ko",
    "charge turn",
    "two turns",
    "2 turns",
    "weather",
    "terrain",
    "protect",
    "substitute",
    "switch",
    "cure paralysis",
    "cure burn",
    "cure poison",
    "140 power if",
    "burn freeze or paralyze",
    "only on sleeping",
    "only if asleep",
    "falls asleep",
    "can't fall asleep",
    "sleeps at end of next turn",
    "use random other learned move"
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

def normalize_effect(
    effect
):

    if not isinstance(
        effect,
        dict
    ):

        return None

    effect_type = str(
        effect.get(
            "effect",
            ""
        )
    ).strip().upper()

    if (
        effect_type
        not in SUPPORTED_EFFECT_TYPES
    ):

        return None

    normalized = copy.deepcopy(
        effect
    )

    normalized[
        "effect"
    ] = effect_type

    if "target" in normalized:

        normalized[
            "target"
        ] = str(
            normalized[
                "target"
            ]
        ).strip().upper()

    if effect_type == "STATUS":

        status = str(
            normalized.get(
                "status",
                ""
            )
        ).strip().upper()

        supported_statuses = {
            "PARALYSIS",
            "POISON",
            "BAD_POISON",
            "BURN",
            "SLEEP",
            "FREEZE"
        }

        if status not in supported_statuses:

            return None

        normalized[
            "status"
        ] = status

    if "roll_group" in normalized:

        normalized[
            "roll_group"
        ] = (
            str(
                normalized[
                    "roll_group"
                ]
            ).strip().upper()
            or
            "PRIMARY"
        )

    if "powder_move" in normalized:

        normalized[
            "powder_move"
        ] = bool(
            normalized[
                "powder_move"
            ]
        )

    if "blocked_target_types" in normalized:

        blocked_target_types = (
            normalized[
                "blocked_target_types"
            ]
        )

        if not isinstance(
            blocked_target_types,
            (
                list,
                tuple,
                set
            )
        ):

            return None

        normalized[
            "blocked_target_types"
        ] = [
            str(
                type_name
            ).strip().upper()
            for type_name
            in blocked_target_types
            if str(
                type_name
            ).strip()
            != ""
        ]

    return normalized

def has_only_supported_effects(move_data):
    effects = move_data.get("effects")
    if effects is None:
        return True
    if not isinstance(effects, list):
        return False
    return all(normalize_effect(effect) is not None for effect in effects)


def is_implemented_move(move_name, move_data):
    if not isinstance(move_data, dict):
        return False, "entry is not an object"

    category = str(move_data.get("category", "")).strip()
    if category not in ("Physical", "Special", "Status"):
        return False, "unsupported category"

    note = str(move_data.get("note", "")).strip().lower()

    if any(term in note for term in UNSUPPORTED_NOTE_TERMS):
        return False, "note names an unimplemented mechanic"

    if not has_only_supported_effects(move_data):
        return False, "contains an unsupported structured effect"

    effects = move_data.get("effects", [])

    if category == "Status":
        if not effects:
            return False, "Status move has no implemented structured effect"
        return True, "implemented Status effect"

    # Ordinary Physical and Special damage already work. A non-empty note is
    # allowed only when it describes supported structured/metadata behavior.
    if not note:
        return True, "basic damaging move"

    if effects:
        return True, "damaging move with implemented effect"

    if any(term in note for term in SUPPORTED_NOTE_TERMS):
        metadata_keys = {
            "priority",
            "critical_stage",
            "always_critical",
            "thaws_user_if_frozen"
        }
        if metadata_keys.intersection(move_data):
            return True, "damaging move with implemented metadata"

    return False, "non-empty note is not backed by implemented metadata"


def clean_move_data(move_data):
    cleaned = copy.deepcopy(move_data)
    effects = cleaned.get("effects")
    if isinstance(effects, list):
        cleaned["effects"] = [
            normalize_effect(effect)
            for effect in effects
            if normalize_effect(effect) is not None
        ]
    return cleaned


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Build pkmn_moves.json from pkmn_moves_1207.json, keeping only "
            "moves supported by the current battle resolver."
        )
    )
    parser.add_argument("--source", default="pkmn_moves_1207.json")
    parser.add_argument("--output", default="pkmn_moves.json")
    args = parser.parse_args()

    source_path = find_existing_path(args.source)
    output_path = (
        source_path.parent / args.output
        if Path(args.output).parent == Path(".")
        else Path(args.output)
    )

    if not source_path.exists():
        raise FileNotFoundError(f"Source file not found: {source_path}")

    source_data = load_json(source_path)
    source_moves = source_data.get("moves")
    if not isinstance(source_moves, dict):
        raise ValueError(f"{source_path} must contain a top-level 'moves' object")

    included = {}
    excluded = []

    for move_name, move_data in source_moves.items():
        keep, reason = is_implemented_move(move_name, move_data)
        if keep:
            included[move_name] = clean_move_data(move_data)
        else:
            excluded.append((move_name, reason))

    if len(included) < 4:
        raise ValueError("Fewer than four implemented moves were found")

    atomic_write_json(output_path, {"moves": included})

    print(f"Source moves: {len(source_moves)}")
    print(f"Implemented moves written: {len(included)}")
    print(f"Excluded moves: {len(excluded)}")
    print(f"Output: {output_path}")

    if excluded:
        report_path = output_path.with_name("pkmn_moves_excluded.txt")
        with report_path.open("w", encoding="utf-8") as file:
            for move_name, reason in excluded:
                file.write(f"{move_name}: {reason}\n")
        print(f"Exclusion report: {report_path}")


if __name__ == "__main__":
    main()
