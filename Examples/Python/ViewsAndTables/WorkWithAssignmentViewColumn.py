"""Export assignment notes with a Python converter.

Source: Examples/CSharp/ExAssignmentViewColumn.cs, WorkWithAssignmentViewColumn.
"""
from pathlib import Path
from aspose.tasks import Project, Asn
from aspose.tasks.saving import Spreadsheet2003SaveOptions
from aspose.tasks.visualization import AssignmentViewColumn


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    project = Project(data_dir / "CreateProject2.mpp")
    options = Spreadsheet2003SaveOptions()
    column = AssignmentViewColumn("Notes", 200, lambda assignment: assignment[Asn.NOTES_TEXT])
    options.assignment_view.columns.append(column)
    for assignment in project.resource_assignments:
        for col in options.assignment_view.columns:
            print(f"Column Field: {col.field}\nColumn Text (converted): {col.get_column_text(assignment)}\n")
    project.save(output_dir / "UsingSpreadsheet2003SaveOptions_out.xml", options)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
