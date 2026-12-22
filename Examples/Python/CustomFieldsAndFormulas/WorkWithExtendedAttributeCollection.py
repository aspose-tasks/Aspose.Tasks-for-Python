"""Modify and copy task extended attribute collections.

Source: Examples/CSharp/ExExtendedAttributeCollection.cs, WorkWithExtendedAttributeCollection.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "ReadTaskExtendedAttributes.mpp")
    task = project.root_task.children.get_by_id(1)
    attributes = task.extended_attributes
    attributes.clear()
    first = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.START, ExtendedAttributeTask.START7, "Start 7")
    second = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.FINISH, ExtendedAttributeTask.FINISH7, "Finish 7")
    project.extended_attributes.append(first)
    project.extended_attributes.append(second)
    print(f"Iterate over task extended attributes of {task[Tsk.NAME]} task:")
    for attribute in attributes:
        print(f"Attribute FieldId: {attribute.field_id}\nAttribute Value: {attribute.date_value}\n")
    attribute1 = first.create_extended_attribute(datetime(2020, 4, 14, 8))
    if attribute1 not in attributes:
        attributes.insert(0, attribute1)
    attribute2 = second.create_extended_attribute(datetime(2020, 4, 14, 17))
    attributes.append(attribute2)
    del attributes[0]
    assert len(attributes) == 1
    print(f"Count of task's extended attributes: {len(attributes)}")
    print(f"Attribute 1 Value: {attributes[0].date_value}")
    other = Project()
    other_task = other.root_task.children.add("Other task")
    other_task.extended_attributes.extend(list(attributes))
    for attribute in other_task.extended_attributes:
        print(f"Other attribute FieldId: {attribute.field_id}\nOther attribute Value: {attribute.date_value}\n")
    if attribute2 in attributes:
        attributes.remove(attribute2)
    while other_task.extended_attributes:
        del other_task.extended_attributes[0]
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
