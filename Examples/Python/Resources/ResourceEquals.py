"""Compare two resource references.

Source: Examples/CSharp/ExResource.cs, ResourceEquals.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Baselines2010.mpp")
    resource1 = project.resources.get_by_id(1)
    resource2 = project.resources.get_by_id(1)
    print(f"Are resources equal: {resource1 == resource2}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
