"""Delete a resource.

Source: Examples/CSharp/ExResource.cs, DeleteResource.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Baselines2010.mpp")
    resource = project.resources.get_by_id(1)
    print(f"Number of resources (before): {len(project.resources)}")
    resource.delete()
    print(f"Number of resources (after): {len(project.resources)}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
