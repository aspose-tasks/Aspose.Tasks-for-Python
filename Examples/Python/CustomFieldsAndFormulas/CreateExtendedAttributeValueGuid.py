"""Compare the UUID of an attribute with its lookup value.

Source: Examples/CSharp/ExExtendedAttribute.cs, CreateExtendedAttributeValueGuid.
"""
from pathlib import Path
from datetime import datetime
from decimal import Decimal
from uuid import UUID

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, TimeUnitType, Tsk, Value


def run(output_dir: Path):
    # ExStart
    project = Project()
    definition = ExtendedAttributeDefinition.create_lookup_task_definition(CustomFieldType.COST, ExtendedAttributeTask.COST1, "My lookup cost")
    task = project.root_task.children.add("Task")
    task[Tsk.START] = datetime(2020, 4, 21, 8)
    task[Tsk.DURATION] = project.get_duration(1, TimeUnitType.DAY)
    task[Tsk.FINISH] = datetime(2020, 4, 21, 17)
    values = []
    for uid, amount in ((1, "10000"), (2, "25000")):
        value = Value()
        value.id = uid
        value.numeric_value = Decimal(amount)
        value.description = f"Val {uid}"
        definition.add_lookup_value(value)
        values.append(value)
    attribute = definition.create_extended_attribute(values[0])
    guid = UUID(str(attribute.value_guid))
    print(f"Extended attribute GUID: {attribute.value_guid}")
    print(f"GUID of the first value in the lookup: {str(values[0].value_guid).upper()}")
    print(f"Are these GUIDs equal: {guid == values[0].value_guid}")
    assert guid == values[0].value_guid
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
