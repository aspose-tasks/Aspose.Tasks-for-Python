"""Inspect table columns.

Source: Examples/CSharp/ExTableField.cs, ReadTableDataFromProjectFile.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadTableDataFromProjectFile
    project = Project(data_dir / "ReadTableData.mpp")
    table = list(project.tables)[0]
    print(f"Print table fields of {table.name}")
    print(f"Table Fields Count: {len(table.table_fields)}")
    for field in table.table_fields:
        print(f"  Field: {field.field.name}")
        print(f"  Width: {field.width}")
        print(f"  Title: {field.title}")
        print(f"  Title Alignment: {field.align_title.name}")
        print(f"  Data Alignment: {field.align_data.name}")
        print(f"  Wrap Header: {field.wrap_header}")
        print(f"  Wrap Text: {field.wrap_text}\n")
    # ExEnd:ReadTableDataFromProjectFile


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
