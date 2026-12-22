"""Read table hash codes.

Source: Examples/CSharp/ExTable.cs, GetHashCodeTable.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "ReadFilterDefinitionData.mpp")
    tables = list(project.tables)
    for table in (tables[0], tables[1]):
        print(f"Table UID: {table.uid} Hash Code: {hash(table)}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
