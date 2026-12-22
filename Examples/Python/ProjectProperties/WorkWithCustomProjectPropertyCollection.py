"""Add and remove custom metadata properties.

Source: Examples/CSharp/ExCustomProjectPropertyCollection.cs, WorkWithCustomProjectPropertyCollection.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadProjectMetaProperties
    project = Project(data_dir / "ReadProjectInfo.mpp")
    props = project.custom_props
    props.add("IsEnterprise", True)
    props.add("Project Start Date", datetime(2020, 4, 16, 8))
    props.add("Precision", 10.0)
    props.add("Custom Name", "MyProject")
    print(f"Count of custom properties: {len(props)}")
    for prop in props:
        print(f"{prop.type}\n{prop.name}\n{prop.value}\n")
    print(f"Custom Name: {props['Custom Name']}")
    for name in props.names:
        print(f"Name: {name}\n")
    if props.contains("Custom Name"):
        props.remove("Custom Name")
    props.clear()
    # ExEnd:ReadProjectMetaProperties


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
