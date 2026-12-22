"""Enumerate resource usage fields and convert them to a list.

Source: Examples/CSharp/ExResourceUsageViewFieldCollection.cs, WorkWithResourceUsageViewFieldCollection.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "ResourceUsageView.mpp")
    view = list(project.views)[2]
    for field in view.field_collection:
        print(f"Field: {field}")
    fields = list(view.field_collection)
    for field in fields:
        print(f"Field (from the list): {field}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
