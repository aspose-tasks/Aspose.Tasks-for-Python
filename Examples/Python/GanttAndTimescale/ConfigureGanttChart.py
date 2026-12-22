"""Add a custom task attribute to a Gantt chart table.

Source: Examples/CSharp/ExProject.cs, ConfigureGanttChart.
"""
from pathlib import Path
from aspose.tasks import ExtendedAttributeDefinition, ExtendedAttributeTask, Field, Project, TableField
from aspose.tasks.visualization import HorizontalStringAlignment
from aspose.tasks.saving import MPPSaveOptions
from aspose.tasks import OperationNotSupportedError


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        data_dir = Path(__file__).resolve().parents[2] / "Data"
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
        list(project.tables)[0].table_fields.insert(3, field)
        options = MPPSaveOptions()
        options.write_view_data = True
        project.save(output_dir / "ConfigureGantChart_out.mpp", options)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
