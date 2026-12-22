"""Construct an attribute from a lookup value.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, WorkWithCreateExtendedAttributeValue.
"""
from pathlib import Path
from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, Value


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    definition = ExtendedAttributeDefinition.create_lookup_task_definition(CustomFieldType.NUMBER, ExtendedAttributeTask.NUMBER10, "Status")
    values = []
    for uid, val, description in ((1, "25", "Active"), (2, "12", "Inactive")):
        value = Value()
        value.id = uid
        value.val = val
        value.description = description
        definition.add_lookup_value(value)
        values.append(value)
    project.extended_attributes.append(definition)
    task = project.root_task.children.add("Task")
    task.extended_attributes.append(definition.create_extended_attribute(values[1]))
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
