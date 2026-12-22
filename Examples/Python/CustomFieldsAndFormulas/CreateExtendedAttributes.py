"""Create a custom field if it does not exist.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, CreateExtendedAttributes.
"""
from pathlib import Path
from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, OperationNotSupportedError
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:CreateExtendedAttributes
        project = Project(data_dir / "Blank2010.mpp")
        definition = project.extended_attributes.get_by_id(int(ExtendedAttributeTask.TEXT1))
        if definition is None:
            definition = ExtendedAttributeDefinition.create_task_definition(ExtendedAttributeTask.TEXT1, "My text field")
            project.extended_attributes.append(definition)
        attribute = definition.create_extended_attribute()
        attribute.text_value = "Text attribute value"
        task = project.root_task.children.add("Task 1")
        task.extended_attributes.append(attribute)
        project.save(output_dir / "CreateExtendedAttributes_out.mpp", SaveFileFormat.MPP)
        # ExEnd:CreateExtendedAttributes
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
