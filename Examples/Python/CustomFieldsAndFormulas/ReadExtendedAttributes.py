"""Read extended attributes.

Source: Examples/CSharp/ExExtendedAttribute.cs, ReadExtendedAttributes.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "ReadTaskExtendedAttributes.mpp")
    for task in project.root_task.children:
        for attribute in task.extended_attributes:
            print(f"Extended Attribute: {attribute}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
