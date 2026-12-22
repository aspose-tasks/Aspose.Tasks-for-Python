"""Add a column to the default view.

Source: Examples/CSharp/ExView.cs, ModifyViewAddColumn.
"""
from pathlib import Path
from aspose.tasks import Field, OperationNotSupportedError, Prj, Project, TableField
from aspose.tasks.visualization import HorizontalStringAlignment
from aspose.tasks.saving import MPPSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:ModifyView
        project = Project()
        project[Prj.NAME] = "Test View Project"
        view = project.default_view
        new_column = TableField()
        new_column.align_data = HorizontalStringAlignment.CENTER
        new_column.title = "My new column"
        new_column.width = 30
        new_column.field = Field.TASK_ACTUAL_DURATION
        view.table.table_fields.append(new_column)
        options = MPPSaveOptions()
        options.write_view_data = True
        project.save(output_dir / "ModifyView_output.mpp", options)
        # ExEnd:ModifyView
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
