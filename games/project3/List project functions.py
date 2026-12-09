import ast
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_PATH = BASE_DIR / "project_function_list.txt"

# Folders that should not be scanned as project source code.
SKIP_FOLDERS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "build",
    "dist",
    "pokeapi_cache",
}


def should_skip(path):
    return any(part in SKIP_FOLDERS for part in path.parts)


def get_signature(node):
    arguments = []

    positional = list(node.args.posonlyargs) + list(node.args.args)
    positional_defaults = [None] * (
        len(positional) - len(node.args.defaults)
    ) + list(node.args.defaults)

    for argument, default in zip(positional, positional_defaults):
        text = argument.arg
        if default is not None:
            text += "=" + ast.unparse(default)
        arguments.append(text)

    if node.args.vararg is not None:
        arguments.append("*" + node.args.vararg.arg)
    elif node.args.kwonlyargs:
        arguments.append("*")

    for argument, default in zip(
        node.args.kwonlyargs,
        node.args.kw_defaults,
    ):
        text = argument.arg
        if default is not None:
            text += "=" + ast.unparse(default)
        arguments.append(text)

    if node.args.kwarg is not None:
        arguments.append("**" + node.args.kwarg.arg)

    prefix = "async def" if isinstance(node, ast.AsyncFunctionDef) else "def"
    return f"{prefix} {node.name}({', '.join(arguments)})"


def collect_definitions(source_path):
    source = source_path.read_text(encoding="utf-8-sig")
    tree = ast.parse(source, filename=str(source_path))
    results = []

    def visit_body(body, class_path=None):
        for node in body:
            if isinstance(node, ast.ClassDef):
                current_class_path = (
                    f"{class_path}.{node.name}"
                    if class_path
                    else node.name
                )
                results.append(
                    (
                        node.lineno,
                        "CLASS",
                        current_class_path,
                        f"class {node.name}",
                    )
                )
                visit_body(node.body, current_class_path)

            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                qualified_name = (
                    f"{class_path}.{node.name}"
                    if class_path
                    else node.name
                )
                kind = "METHOD" if class_path else "FUNCTION"
                results.append(
                    (
                        node.lineno,
                        kind,
                        qualified_name,
                        get_signature(node),
                    )
                )

                # Also find functions nested inside this function.
                visit_body(node.body, qualified_name)

    visit_body(tree.body)
    return sorted(results, key=lambda item: item[0])


def main():
    python_files = sorted(
        path
        for path in BASE_DIR.rglob("*.py")
        if path != Path(__file__).resolve()
        and not should_skip(path.relative_to(BASE_DIR))
    )

    lines = [
        "PROJECT FUNCTION LIST",
        "",
        f"Python files scanned: {len(python_files)}",
        "",
    ]

    total_definitions = 0
    parse_errors = []

    for source_path in python_files:
        relative_path = source_path.relative_to(BASE_DIR)
        lines.append("=" * 72)
        lines.append(str(relative_path))
        lines.append("=" * 72)

        try:
            definitions = collect_definitions(source_path)
        except (OSError, UnicodeError, SyntaxError) as error:
            parse_errors.append(f"{relative_path}: {error}")
            lines.append(f"ERROR: {error}")
            lines.append("")
            continue

        if not definitions:
            lines.append("(No classes or functions found.)")
            lines.append("")
            continue

        total_definitions += len(definitions)

        for line_number, kind, qualified_name, signature in definitions:
            lines.append(
                f"Line {line_number:>5}  {kind:<8}  "
                f"{qualified_name}"
            )
            lines.append(f"             {signature}")

        lines.append("")

    lines.insert(
        4,
        f"Classes/functions/methods found: {total_definitions}",
    )
    lines.insert(5, "")

    if parse_errors:
        lines.extend([
            "=" * 72,
            "PARSE ERRORS",
            "=" * 72,
        ])
        lines.extend(parse_errors)
        lines.append("")

    OUTPUT_PATH.write_text("\n".join(lines), encoding="utf-8")

    print(f"Scanned {len(python_files)} Python files.")
    print(f"Found {total_definitions} definitions.")
    print(f"Parse errors: {len(parse_errors)}")
    print(f"Created: {OUTPUT_PATH.name}")


if __name__ == "__main__":
    main()
