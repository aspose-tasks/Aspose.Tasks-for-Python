"""Read resource hash codes.

Source: Examples/CSharp/ExResource.cs, GetResourceHashCode.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project.mpp")
    for resource in (project.resources.get_by_id(1), project.resources.get_by_id(2)):
        print(f"Resource UID: {resource[Rsc.UID]} Hash Code: {hash(resource)}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
