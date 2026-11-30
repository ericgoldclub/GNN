"""Replace or insert one notebook cell with the contents of a source file.

Usage: notebook_cell.py <notebook> <replace|insert-after> <cell-id> <source-file>
Cell type follows the source file's extension: .md -> markdown, anything else -> code.
Prints the id of the written cell.
"""
import sys
from pathlib import Path

import nbformat


def new_cell(source_path):
    source = Path(source_path).read_text().rstrip("\n")
    if source_path.endswith(".md"):
        return nbformat.v4.new_markdown_cell(source)
    return nbformat.v4.new_code_cell(source)


def cell_index(notebook, cell_id):
    for index, cell in enumerate(notebook.cells):
        if cell.get("id") == cell_id:
            return index
    raise SystemExit(f"no cell with id {cell_id}")


def main(notebook_path, mode, cell_id, source_path):
    notebook = nbformat.read(notebook_path, as_version=4)
    index = cell_index(notebook, cell_id)
    cell = new_cell(source_path)
    if mode == "replace":
        if notebook.cells[index].cell_type != cell.cell_type:
            raise SystemExit("replace must keep the cell type")
        notebook.cells[index].source = cell.source
        cell = notebook.cells[index]
    elif mode == "insert-after":
        notebook.cells.insert(index + 1, cell)
    else:
        raise SystemExit(f"unknown mode {mode}")
    nbformat.validate(notebook)
    nbformat.write(notebook, notebook_path)
    print(cell["id"])


if __name__ == "__main__":
    main(*sys.argv[1:])
