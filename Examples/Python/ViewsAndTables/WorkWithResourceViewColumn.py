"""Render custom resource columns.

Source: Examples/CSharp/ExResourceViewColumn.cs, WorkWithResourceViewColumn.
"""
from pathlib import Path
from aspose.tasks import Project, Field, Rsc
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import ResourceViewColumn, ProjectView, PresentationFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithResourceViewColumn
    project = Project(data_dir / "Project2.mpp")
    resource = project.resources.get_by_id(1)
    columns = [
        ResourceViewColumn(100, Field.RESOURCE_NAME),
        ResourceViewColumn(100, Field.RESOURCE_ACTUAL_WORK),
        ResourceViewColumn(100, Field.RESOURCE_COST),
        ResourceViewColumn("Resource Cost2", 80, lambda res: str(res[Rsc.COST])),
        ResourceViewColumn("Resource Cost2", 80, lambda res: str(res[Rsc.COST]), Field.RESOURCE_COST2),
    ]
    for column in columns:
        print(f"Column Name: {column.name}\nColumn Field: {column.field}\nColumn Text: {column.get_column_text(resource)}\n")
    options = PdfSaveOptions()
    options.view = ProjectView(columns)
    options.presentation_format = PresentationFormat.RESOURCE_USAGE
    project.save(output_dir / "WorkWithAssignmentViewColumn_out.pdf", options)
    # ExEnd:WorkWithResourceViewColumn


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
