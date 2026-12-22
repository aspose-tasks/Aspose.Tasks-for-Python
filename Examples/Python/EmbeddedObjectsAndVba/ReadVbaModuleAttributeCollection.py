"""Enumerate VBA module attributes.

Source: Examples/CSharp/ExVbaModuleAttributeCollection.cs, ReadModuleAttributesInformation.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "VbaProject.mpp")
    for module in project.vba_project.modules:
        print(f"Attributes Count: {len(module.attributes)}")
        for attribute in module.attributes:
            print(f"Attribute Name: {attribute.key}")
            print(f"Attribute Value: {attribute.value}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
