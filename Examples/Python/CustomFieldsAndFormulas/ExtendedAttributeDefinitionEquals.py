"""Compare extended attribute definitions.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, ExtendedAttributeDefinitionEquals.
"""
from pathlib import Path
from aspose.tasks import ExtendedAttributeTask, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "MultipleOutlineValues2016.mpp")
    first = project.extended_attributes.get_by_id(int(ExtendedAttributeTask.START3))
    second = project.extended_attributes.get_by_id(int(ExtendedAttributeTask.DURATION2))
    print(f"ExtendedAttribute 1 Field Id: {first.field_id}")
    print(f"ExtendedAttribute 2 Field Id: {second.field_id}")
    print(f"Are extended attributes equal: {first == second}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
