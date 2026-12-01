#!/usr/bin/env python3
"""Extract one practical from a Jupyter Notebook into code001.py."""

import json
import re
from pathlib import Path


def practical_number_from_cell(cell):
    """Return the practical number if this cell starts with a practical heading."""
    source = cell.get("source", "")
    if isinstance(source, list):
        source = "".join(source)

    # Match headings such as "# Practical 6:" or "**Practical 12**".
    match = re.search(
        r"(?im)^\s*(?:\#\s*)?(?:\*\*)?\s*Practical\s*#?\s*(\d+)\b",
        source,
    )
    return int(match.group(1)) if match else None


def main():
    notebook_path = Path(__file__).resolve().parent / "python_security_practicals(1).ipynb"
    if not notebook_path.exists():
        notebook_path = Path(input(
            "Enter the full path to the .ipynb file: "
        ).strip().strip('"'))

    if not notebook_path.is_file():
        print(f"Notebook not found: {notebook_path}")
        return

    try:
        with notebook_path.open("r", encoding="utf-8") as file:
            notebook = json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        print(f"Could not read notebook: {error}")
        return

    practicals = {}
    for cell in notebook.get("cells", []):
        if cell.get("cell_type") != "code":
            continue

        source = cell.get("source", "")
        if isinstance(source, list):
            source = "".join(source)

        number = practical_number_from_cell(cell)
        if number is not None:
            practicals.setdefault(number, []).append(source)

    if not practicals:
        print("No practicals with headings were found in the notebook.")
        return

    print("Available practicals:", ", ".join(map(str, sorted(practicals))))
    choice = input("Which practical number do you want? ").strip()

    if not choice.isdigit():
        print("Please enter a valid practical number.")
        return

    number = int(choice)
    if number not in practicals:
        print(f"Practical {number} was not found in the notebook.")
        return

    # Preserve the original code-cell content as closely as possible.
    output_path = Path(__file__).resolve().parent / "code001.py"
    combined_code = "\n\n".join(practicals[number])
    output_path.write_text(combined_code.rstrip() + "\n", encoding="utf-8")
    print(f"Practical {number} saved to: {output_path}")


if __name__ == "__main__":
    main()
