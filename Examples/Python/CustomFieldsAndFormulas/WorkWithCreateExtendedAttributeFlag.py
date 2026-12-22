"""Construct a Boolean resource attribute.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, WorkWithCreateExtendedAttributeFlag.
"""
from pathlib import Path
from aspose.tasks import ExtendedAttributeDefinition, ExtendedAttributeResource, Project, ResourceType, Rsc


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    resource = project.resources.add("Resource 1")
    resource[Rsc.TYPE] = ResourceType.COST
    definition = ExtendedAttributeDefinition.create_resource_definition(ExtendedAttributeResource.FLAG7, "My Custom Flag")
    resource.extended_attributes.append(definition.create_extended_attribute(True))
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
