"""Read built-in project metadata.

Source: Examples/CSharp/ExBuiltInProjectPropertyCollection.cs, ReadProjectMetaProperties.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadProjectMetaProperties
    project = Project(data_dir / "ReadProjectInfo.mpp")
    props = project.built_in_props
    for label, value in (
        ("Author", props.author), ("Category", props.category), ("Comments", props.comments),
        ("Company", props.company), ("HyperlinkBase", props.hyperlink_base), ("Keywords", props.keywords),
        ("Manager", props.manager), ("Subject", props.subject), ("Title", props.title),
    ):
        print(f"{label}: {value}")
    for prop in props:
        print(f"Name: {prop.name}\nValue: {prop.value}\nProp As String: {prop}\n")
    # ExEnd:ReadProjectMetaProperties


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
