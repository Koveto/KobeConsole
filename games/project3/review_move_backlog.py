"""Read-only move backlog audit for project3.

Inputs (all in data/, except the source may also be at project root):
  pkmn_moves_1207.json, pkmn_moves.json, canonical_learnset_audit.json
Outputs (data/):
  move_review.json, move_review.md

Never changes the source, generated moves, or species data.
"""
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
SOURCE = next((p for p in (ROOT / "pkmn_moves_1207.json", DATA / "pkmn_moves_1207.json") if p.is_file()), None)
GENERATED = DATA / "pkmn_moves.json"
CANONICAL = DATA / "canonical_learnset_audit.json"
OUTPUT_JSON = DATA / "move_review.json"
OUTPUT_MD = DATA / "move_review.md"

# Explicit classification overrides can be revised as mechanics are implemented.
# All other entries are classified conservatively from their source notes.
MANUAL_GROUPS = {
    "Hidden Power": "SPECIALIZED", "Transform": "SPECIALIZED",
    "Sketch": "SPECIALIZED", "Teleport": "SPECIALIZED",
}

CORE_GROUP_PATTERNS = [
    ("CRITICAL_HIT", r"\b(high crit|critical|crit)\b"),
    ("STAT_STAGE", r"(?<!\w)[+-]\s*\d+\s*(?:attack|defense|special attack|special defense|speed|accuracy|evasion|all stat)|\braise\b|\blower\b"),
    ("STATUS_CONDITION", r"\b(paraly[sz]|poison|burn|freeze|frozen|sleep)\b"),
    ("HEALING_AND_DRAIN", r"\b(heal|recovery|recover|drain|synthesis|moonlight)\b"),
    ("MULTI_HIT", r"\b(multi.hit|2-5|2x|x3|hit once)\b"),
    ("MULTI_TURN", r"\b(charge turn|recharge|repeat|two turns|2 turns|next turn|later)\b"),
    ("SWITCH_AND_TRAP", r"\b(switch|flee|trap|prevent.*switch)\b"),
    ("WEATHER_AND_FIELD", r"\b(weather|terrain|sunny|rain|sandstorm|hail|screen)\b"),
    ("OTHER_COMPLEX", r"\b(confus|flinch|recoil|ohko|item|ability|transform|copy|counter|protect|substitute)\b"),
]

def read_json(path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)

def normalize(value):
    return re.sub(r"[^a-z0-9]", "", str(value).lower())

def classify(name, source, implemented):
    if implemented:
        return "IMPLEMENTED"
    if name in MANUAL_GROUPS:
        return MANUAL_GROUPS[name]
    note = str(source.get("note", "")).lower()
    groups = [label for label, pat in CORE_GROUP_PATTERNS if re.search(pat, note)]
    if source.get("effects") or any(key in source for key in ("critical_stage", "always_critical", "thaws_user_if_frozen")):
        return "STRUCTURED_BUT_EXCLUDED"
    if len(groups) > 1:
        return "MULTIPLE_MECHANICS"
    if groups:
        return groups[0]
    return "REVIEW_UNCLASSIFIED"

def main():
    if SOURCE is None:
        raise SystemExit("Missing pkmn_moves_1207.json in project root or data/")
    for path in (GENERATED, CANONICAL):
        if not path.is_file():
            raise SystemExit(f"Missing {path}; run the existing generator/audit first")
    source_data, generated_data, audit = map(read_json, (SOURCE, GENERATED, CANONICAL))
    source = source_data.get("moves")
    generated = generated_data.get("moves")
    if not isinstance(source, dict) or not isinstance(generated, dict):
        raise SystemExit("Expected top-level 'moves' objects in both move files")
    pokemon = audit.get("pokemon")
    if not isinstance(pokemon, list):
        raise SystemExit("Expected 'pokemon' array in canonical_learnset_audit.json")

    # The canonical audit records unimplemented move slugs and eligible species.
    canonical_users = defaultdict(set)
    for entry in pokemon:
        species = entry.get("project_name")
        if not species:
            continue
        for record in entry.get("unimplemented_moves", []):
            slug = record.get("move_slug", "")
            if slug:
                canonical_users[normalize(slug)].add(species)

    # If two source names normalize identically, do not silently merge them.
    normalized_names = defaultdict(list)
    for name in source:
        normalized_names[normalize(name)].append(name)

    records = []
    groups = defaultdict(list)
    for name, item in source.items():
        if not isinstance(item, dict):
            item = {}
        is_implemented = name in generated
        key = normalize(name)
        users = sorted(canonical_users.get(key, set()))
        group = classify(name, item, is_implemented)
        record = {
            "name": name, "implemented": is_implemented, "group": group,
            "category": item.get("category", ""), "type": item.get("type", ""),
            "note": item.get("note", ""), "structured_effects": item.get("effects", []),
            "critical_stage": item.get("critical_stage", 0),
            "canonical_species_count": len(users), "canonical_species": users,
            "name_match_collision": len(normalized_names[key]) > 1,
        }
        records.append(record)
        groups[group].append(record)

    generated_only = sorted(set(generated) - set(source))
    summary = {
        "source_count": len(source), "implemented_count": sum(x["implemented"] for x in records),
        "unimplemented_count": sum(not x["implemented"] for x in records),
        "group_counts": {k: len(v) for k, v in sorted(groups.items())},
        "generated_only": generated_only,
        "name_collisions": {k: v for k, v in normalized_names.items() if len(v) > 1},
    }
    DATA.mkdir(parents=True, exist_ok=True)
    OUTPUT_JSON.write_text(json.dumps({"summary": summary, "moves": records}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ["# Move implementation review", "", "Generated from the move source, active compiled move data, and canonical learnset audit. Categories are **review suggestions**, not proof mechanics are supported.", "", "## Summary", "", f"- Source moves: {summary['source_count']}", f"- Implemented: {summary['implemented_count']}", f"- Remaining: {summary['unimplemented_count']}", ""]
    for group, items in sorted(groups.items(), key=lambda kv: (kv[0] == "IMPLEMENTED", kv[0])):
        lines += [f"## {group} ({len(items)})", ""]
        for row in sorted(items, key=lambda x: (-x["canonical_species_count"], x["name"])):
            species = row["canonical_species"]
            examples = ", ".join(species[:8])
            suffix = f", +{len(species)-8} more" if len(species) > 8 else ""
            lines.append(f"- **{row['name']}** | {row['type']} {row['category']} | {row['canonical_species_count']} canonical species | {row['note'] or '(no note)'}" + (f" | {examples}{suffix}" if species else ""))
        lines.append("")
    if generated_only:
        lines += ["## Generated-only moves", "", *[f"- {n}" for n in generated_only], ""]
    if summary["name_collisions"]:
        lines += ["## Ambiguous normalized names", "", *[f"- {names}" for names in summary["name_collisions"].values()], ""]
    OUTPUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Source: {summary['source_count']} | implemented: {summary['implemented_count']} | remaining: {summary['unimplemented_count']}")
    for group, count in summary["group_counts"].items():
        print(f"  {group}: {count}")
    print(f"Reports: {OUTPUT_MD.name} and {OUTPUT_JSON.name}")
    print("No active game files changed.")

if __name__ == "__main__":
    main()
