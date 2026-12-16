import json
import shutil
import tempfile
from datetime import datetime
from pathlib import Path

from validate_canonical_learnset_preview import (
    validate_preview
)


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

ACTIVE = DATA / "pkmn_stats.json"

PREVIEW = (
    DATA / "pkmn_stats_canonical_preview.json"
)

MOVES = DATA / "pkmn_moves.json"

AUDIT = DATA / "canonical_learnset_audit.json"


TEMPORARY_EXCEPTIONS = {
    "Abra",
    "Ditto",
    "Unown",
    "Smeargle"
}


def load_json(path):

    with path.open(
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def main():

    active_data = load_json(ACTIVE)
    preview_data = load_json(PREVIEW)
    move_data = load_json(MOVES)
    audit_data = load_json(AUDIT)

    validation = validate_preview(
        active_data=active_data,
        preview_data=preview_data,
        move_data=move_data
    )

    if not validation["valid"]:

        print(
            "PROMOTION CANCELLED: VALIDATION FAILED"
        )

        for error in validation["errors"]:

            print(error)

        return

    active_pokemon = active_data["pokemon"]
    preview_pokemon = preview_data["pokemon"]

    if len(active_pokemon) != 392:

        print(
            "PROMOTION CANCELLED: UNEXPECTED "
            "POKEMON COUNT"
        )

        return

    audit_summary = audit_data.get(
        "summary",
        {}
    )

    if (
        audit_summary.get("pokemon_audited") != 392
        or
        audit_summary.get("pokemon_unmatched") != 0
        or
        audit_summary.get("type_mismatches") != 0
    ):

        print(
            "PROMOTION CANCELLED: AUDIT INCOMPLETE"
        )

        return

    audit_records = {
        record["project_name"]: record
        for record in audit_data.get(
            "pokemon",
            []
        )
    }

    if len(audit_records) != 392:

        print(
            "PROMOTION CANCELLED: AUDIT RECORD "
            "COUNT MISMATCH"
        )

        return

    actual_exceptions = set()

    for pokemon in preview_pokemon:

        name = pokemon["name"]

        record = audit_records.get(name)

        if record is None:

            print(
                f"PROMOTION CANCELLED: NO AUDIT FOR {name}"
            )

            return

        canonical_moves = [
            entry["project_move_name"]
            for entry in record.get(
                "implemented_moves",
                []
            )
        ]

        temporary_moves = record.get(
            "temporary_noncanonical_moves",
            []
        )

        if temporary_moves:

            actual_exceptions.add(name)

            if (
                name not in TEMPORARY_EXCEPTIONS
                or
                temporary_moves != ["Tackle"]
                or
                canonical_moves
            ):

                print(
                    f"PROMOTION CANCELLED: INVALID "
                    f"EXCEPTION FOR {name}"
                )

                return

        expected_moves = (
            canonical_moves + temporary_moves
        )

        if pokemon["moves"] != expected_moves:

            print(
                f"PROMOTION CANCELLED: LEARNSET "
                f"MISMATCH FOR {name}"
            )

            return

    if actual_exceptions != TEMPORARY_EXCEPTIONS:

        print(
            "PROMOTION CANCELLED: TEMPORARY "
            "EXCEPTIONS DO NOT MATCH"
        )

        return

    print(
        "CANONICAL LEARNSET VALIDATION PASSED"
    )

    print(
        f"Pokemon: {len(active_pokemon)}"
    )

    print(
        f"Temporary exceptions: "
        f"{len(actual_exceptions)}"
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    backup_path = DATA / (
        f"pkmn_stats.json.backup_{timestamp}"
    )

    shutil.copy2(
        ACTIVE,
        backup_path
    )

    print(
        f"Backup created: {backup_path}"
    )

    #
    # Preserve every existing field except moves.
    #

    for active, preview in zip(
        active_pokemon,
        preview_pokemon
    ):

        active["moves"] = list(
            preview["moves"]
        )

    temporary_path = None

    try:

        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            suffix=".json",
            dir=DATA,
            delete=False
        ) as file:

            temporary_path = Path(
                file.name
            )

            json.dump(
                active_data,
                file,
                indent=1,
                ensure_ascii=False
            )

            file.write("\n")

        #
        # Verify the newly written JSON before replacing
        # active data.
        #

        verified_data = load_json(
            temporary_path
        )

        if verified_data != preview_data:

            raise ValueError(
                "Written data differs from preview"
            )

        temporary_path.replace(
            ACTIVE
        )

    finally:

        if (
            temporary_path is not None
            and
            temporary_path.exists()
        ):

            temporary_path.unlink()

    print()
    print(
        "CANONICAL LEARNSETS PROMOTED SUCCESSFULLY"
    )

    print(
        "All 392 Pokemon now use the validated movesets."
    )

    print(
        "The four temporary Tackle exceptions remain."
    )


if __name__ == "__main__":

    main()