"""Set a resource custom numeric field.

Source: Examples/CSharp/ExResource.cs, SetResourceExtendedAttributes.
"""
from pathlib import Path
from decimal import Decimal

from aspose.tasks import ExtendedAttributeDefinition, ExtendedAttributeResource, OperationNotSupportedError, Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:SetResourceExtendedAttributes
        project = Project(data_dir / "ResourceExtendedAttributes.mpp")
        # Look up a resource field rather than the task field with the same name.
        definition = project.extended_attributes.get_by_id(int(ExtendedAttributeResource.NUMBER1))
        if definition is None:
            definition = ExtendedAttributeDefinition.create_resource_definition(ExtendedAttributeResource.NUMBER1, "Age")
            project.extended_attributes.append(definition)
        attribute = definition.create_extended_attribute()
        attribute.numeric_value = Decimal("30.5345")
        resource = project.resources.add("R1")
        resource.extended_attributes.append(attribute)
        project.save(output_dir / "ResourceExtendedAttributes_out.mpp", SaveFileFormat.MPP)
        # ExEnd:SetResourceExtendedAttributes
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
