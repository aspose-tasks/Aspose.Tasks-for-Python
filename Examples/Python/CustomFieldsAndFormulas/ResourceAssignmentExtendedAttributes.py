"""Add an assignment custom lookup field.

Source: Examples/CSharp/ExResourceAssignment.cs, ResourceAssignmentExtendedAttributes.
"""
from pathlib import Path
from decimal import Decimal

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeResource, Project, Value


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Blank2010.mpp")
    task = project.root_task.children.add("Task")
    resource = project.resources.add("Resource")
    assignment = project.resource_assignments.add(task, resource)
    definition = ExtendedAttributeDefinition.create_lookup_resource_definition(
        CustomFieldType.COST, ExtendedAttributeResource.COST5, "My lookup resource cost"
    )
    project.extended_attributes.append(definition)
    first = Value()
    first.numeric_value = Decimal("1500")
    first.description = "Val 1"
    first.id = 1
    first.val = "1500"
    second = Value()
    second.numeric_value = Decimal("2500")
    second.description = "Val 2"
    second.id = 2
    definition.add_lookup_value(first)
    definition.add_lookup_value(second)
    attribute = definition.create_extended_attribute(first)
    assignment.extended_attributes.append(attribute)
    print(f"Number of assignment's extended attribute: {len(assignment.extended_attributes)}")
    for attribute in assignment.extended_attributes:
        print(f"Extended attribute alias: {attribute.attribute_definition.alias}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
