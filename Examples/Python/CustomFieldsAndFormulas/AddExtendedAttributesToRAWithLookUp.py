"""Add task and resource lookup fields to an assignment.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, AddExtendedAttributesToRAWithLookUp.
"""
from pathlib import Path
from decimal import Decimal

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, ExtendedAttributeResource, Value


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:AddExtendedAttributesToRAWithLookUp
    project = Project(data_dir / "Blank2010.mpp")
    resource = project.resources.get_by_id(1)
    task = project.root_task.children.get_by_id(1)
    assignment = project.resource_assignments.add(task, resource)
    resource_definition = ExtendedAttributeDefinition.create_lookup_resource_definition(CustomFieldType.COST, ExtendedAttributeResource.COST5, "My lookup resource cost")
    project.extended_attributes.append(resource_definition)
    def make_value(uid, amount, description, val=None):
        value = Value()
        value.id = uid
        value.numeric_value = Decimal(amount)
        value.description = description
        if val is not None:
            value.val = val
        return value
    first = make_value(1, "1500", "Val 1", "1500")
    second = make_value(2, "2500", "Val 2")
    resource_definition.add_lookup_value(first)
    resource_definition.add_lookup_value(second)
    assignment.extended_attributes.append(resource_definition.create_extended_attribute(first))
    task_definition = ExtendedAttributeDefinition.create_lookup_task_definition(CustomFieldType.COST, ExtendedAttributeTask.COST4, "My lookup task cost")
    project.extended_attributes.append(task_definition)
    task_first = make_value(3, "18", "Task val 1", "18")
    resource_second = make_value(4, "30", "Task val 2")
    wrong = make_value(5, "99", "Task val Wrong", "18")
    task_definition.add_lookup_value(task_first)
    resource_definition.add_lookup_value(resource_second)
    assignment.extended_attributes.append(task_definition.create_extended_attribute(task_first))
    task_definition.remove_lookup_value(wrong)
    # ExEnd:AddExtendedAttributesToRAWithLookUp


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
