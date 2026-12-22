"""Assign a text style modification callback.

Source: Examples/CSharp/ExViewColumn.cs, WorkWithViewColumn.
"""
from pathlib import Path
from aspose.tasks import Project, Field, Tsk, BackgroundPattern
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import ResourceViewColumn, ProjectView, PresentationFormat, HorizontalStringAlignment
from aspose.tasks.types import Color


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithViewColumn
    class MyTextStyleCallback:
        def before_task_text_style_applied(self, args):
            if args.task[Tsk.UID] % 2 == 0:
                args.cell_text_style.background_color = Color.cyan if args.column.string_alignment == HorizontalStringAlignment.CENTER else Color.red
                args.cell_text_style.background_pattern = BackgroundPattern.SOLID_FILL
            else:
                args.cell_text_style.color = Color.dark_green

    project = Project(data_dir / "Project2.mpp")
    options = PdfSaveOptions()
    columns = [ResourceViewColumn(100, field) for field in (Field.RESOURCE_NAME, Field.RESOURCE_ACTUAL_WORK, Field.RESOURCE_COST)]
    columns[0].text_style_modification_callback = MyTextStyleCallback()
    for column in columns:
        print(f"Column Name: {column.name}\nColumn Field: {column.field}\nColumn Width: {column.width}\nColumn Callback: {column.text_style_modification_callback}\n")
    options.view = ProjectView(columns)
    options.presentation_format = PresentationFormat.RESOURCE_USAGE
    project.save(output_dir / "WorkWithViewColumn_out.pdf", options)
    # ExEnd:WorkWithViewColumn


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
