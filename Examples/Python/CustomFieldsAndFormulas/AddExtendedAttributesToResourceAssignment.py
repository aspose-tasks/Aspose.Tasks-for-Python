"""Create cost custom fields for an assignment.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, AddExtendedAttributesToResourceAssignment.
"""
from pathlib import Path
from decimal import Decimal

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, ExtendedAttributeResource, OperationNotSupportedError
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:AddExtendedAttributesToResourceAssignment
        project = Project(data_dir / "Blank2010.mpp")
        task = project.root_task.children.add("Task")
        resource = project.resources.add("Rsc")
        assignment = project.resource_assignments.add(task, resource)
        resource_definition = ExtendedAttributeDefinition.create_resource_definition(CustomFieldType.COST, ExtendedAttributeResource.COST5, "My cost")
        task_definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.COST, ExtendedAttributeTask.COST5, "My cost for task")
        for definition, amount in ((resource_definition, "1500"), (task_definition, "2300")):
            project.extended_attributes.append(definition)
            attribute = definition.create_extended_attribute()
            attribute.numeric_value = Decimal(amount)
            assignment.extended_attributes.append(attribute)
        project.save(output_dir / "AddExtendedAttributesToResourceAssignment_out.mpp", SaveFileFormat.MPP)
        # ExEnd:AddExtendedAttributesToResourceAssignment
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
