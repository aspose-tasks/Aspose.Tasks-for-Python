"""Compare project tables.

Source: Examples/CSharp/ExTable.cs, EqualsTable.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "ReadFilterDefinitionData.mpp")
    tables = list(project.tables)
    table1, table2 = tables[0], tables[1]
    print(f"Table 1 UID: {table1.uid}")
    print(f"Table 2 UID: {table2.uid}")
    print(f"Are tables equal: {table1 == table2}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
