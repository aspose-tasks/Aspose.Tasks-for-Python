"""Add a custom attribute column to a table.

Source: Examples/CSharp/ExTable.cs, WorkWithTableFields.
"""
from pathlib import Path
from aspose.tasks import ExtendedAttributeDefinition, ExtendedAttributeTask, Field, OperationNotSupportedError, Project, TableField
from aspose.tasks.visualization import HorizontalStringAlignment
from aspose.tasks.saving import MPPSaveOptions


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:WorkWithTableFields
        project = Project(data_dir / "Project5.mpp")
        task = project.root_task.children.add("New Activity")
        definition = ExtendedAttributeDefinition.create_task_definition(ExtendedAttributeTask.TEXT1, None)
        project.extended_attributes.append(definition)
        task.extended_attributes.append(definition.create_extended_attribute("Activity attribute"))
        field = TableField()
        field.field = Field.TASK_TEXT1
        field.width = 20
        field.title = "Custom attribute"
        field.align_title = HorizontalStringAlignment.CENTER
        field.align_data = HorizontalStringAlignment.CENTER
        table = list(project.tables)[0]
        table.table_fields.insert(3, field)
        options = MPPSaveOptions()
        options.write_view_data = True
        project.save(output_dir / "ConfigureGanttChart_out.mpp", options)
        # ExEnd:WorkWithTableFields
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
