"""Inventory Python functions and methods in the project without importing game code.
Run: python list_project_functions.py
Writes: project_functions.txt next to this script.
"""
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "project_functions.txt"
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", "build", "dist"}
KEYWORDS = ("endless", "battle_end", "battle_outcome", "battle_result", "next_opponent", "next_trainer", "streak", "single_battle")


def collect_functions(tree):
    found = []

    def visit(node, parents):
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                qualified = ".".join(parents + [child.name])
                found.append((child.lineno, qualified, isinstance(child, ast.AsyncFunctionDef)))
                visit(child, parents + [child.name])
            elif isinstance(child, ast.ClassDef):
                visit(child, parents + [child.name])
            else:
                visit(child, parents)

    visit(tree, [])
    return sorted(found)


def main():
    files = sorted(p for p in ROOT.rglob("*.py") if not any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts))
    lines = ["PROJECT 3 PYTHON FUNCTION INVENTORY", "Project root: " + str(ROOT), ""]
    total = 0
    matches = []
    errors = []

    for path in files:
        relative = path.relative_to(ROOT).as_posix()
        try:
            source = path.read_text(encoding="utf-8-sig")
            tree = ast.parse(source, filename=relative)
            functions = collect_functions(tree)
        except (OSError, UnicodeError, SyntaxError) as exc:
            errors.append(f"{relative}: {exc}")
            continue

        lines.append("=" * 70)
        lines.append(f"{relative} ({len(functions)} functions/methods)")
        lines.append("=" * 70)
        for lineno, name, is_async in functions:
            entry = f"  line {lineno:5d}  {'async ' if is_async else ''}{name}()"
            lines.append(entry)
            total += 1
            if any(word in name.lower() for word in KEYWORDS):
                matches.append(f"{relative}:{lineno}  {name}()")
        lines.append("")

    lines.extend(["=" * 70, "POSSIBLE ENDLESS BATTLE / NEXT OPPONENT FUNCTIONS", "=" * 70])
    lines.extend(matches or ["No function names matched the keywords."])
    lines.extend(["", f"Scanned {len(files)} Python files; found {total} functions/methods."])
    if errors:
        lines.extend(["", "FILES THAT COULD NOT BE PARSED:", *errors])
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Scanned {len(files)} Python files; found {total} functions/methods.")
    print(f"Possible Endless Battle functions: {len(matches)}")
    print(f"Saved: {OUTPUT}")


if __name__ == "__main__":
    main()
