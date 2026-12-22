"""Use the custom field type enum.

Source: Examples/CSharp/ExCustomFieldType.cs, WorkWithCustomFieldType.
"""
from pathlib import Path
from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.TEXT, ExtendedAttributeTask.TEXT1, "MyText")
    project.extended_attributes.append(definition)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
