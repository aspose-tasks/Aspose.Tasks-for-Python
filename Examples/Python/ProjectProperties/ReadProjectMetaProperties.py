"""Read built-in and custom project metadata.

Source: Examples/CSharp/ExProject.cs, ReadProjectMetaProperties.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadProjectMetaProperties
    project = Project(data_dir / "ReadProjectInfo.mpp")
    for prop in project.custom_props:
        print(prop.type)
        print(prop.name)
        print(prop.value)
    print(project.built_in_props.author)
    print(project.built_in_props.title)
    for prop in project.built_in_props:
        print(prop.name)
        print(prop.value)
    # ExEnd:ReadProjectMetaProperties


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
