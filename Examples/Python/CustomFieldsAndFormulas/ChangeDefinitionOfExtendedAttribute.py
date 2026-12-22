"""Create a new extended attribute with a different definition.

Source: Examples/CSharp/ExExtendedAttribute.cs, ChangeDefinitionOfExtendedAttribute.
"""
from pathlib import Path
from datetime import datetime
from decimal import Decimal

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, TimeUnitType, Tsk


def run(output_dir: Path):
    # ExStart:ChangeExtendedAttributeDefinition
    project = Project()
    definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.COST, ExtendedAttributeTask.COST1, "")
    definition.alias = "Difference between Cost and Actual Cost"
    definition.formula = "[Cost]-[Actual Cost]"
    project.extended_attributes.append(definition)
    task = project.root_task.children.add("Task")
    task[Tsk.START] = datetime(2020, 4, 21, 8)
    task[Tsk.DURATION] = project.get_duration(1, TimeUnitType.DAY)
    task[Tsk.FINISH] = datetime(2020, 4, 21, 17)
    task[Tsk.DEADLINE] = datetime(2020, 4, 22, 17)
    task[Tsk.COST] = Decimal("20")
    task[Tsk.ACTUAL_COST] = Decimal("13")
    attribute = definition.create_extended_attribute()
    task.extended_attributes.append(attribute)
    print("Before change:")
    print(f"Alias: {definition.alias}")
    print(f"Field Id: {attribute.field_id}")
    print(f"Value: {attribute.numeric_value}")
    new_definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.DATE, ExtendedAttributeTask.DATE1, "")
    new_definition.alias = "Days from finish to deadline"
    new_definition.formula = "[Deadline] - [Finish]"
    project.extended_attributes.append(new_definition)
    attribute = new_definition.create_extended_attribute()
    print("\nAfter change:")
    print(f"Alias: {new_definition.alias}")
    print(f"Field Id: {attribute.field_id}")
    print(f"Value: {attribute.date_value.day}")
    # ExEnd:ChangeExtendedAttributeDefinition


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
