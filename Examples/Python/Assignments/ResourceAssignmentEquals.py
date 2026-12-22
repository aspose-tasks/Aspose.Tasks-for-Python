"""Compare resource assignments.

Source: Examples/CSharp/ExResourceAssignment.cs, ResourceAssignmentEquals.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "BaselineTD2010_3.mpp")
    first = project.resource_assignments.get_by_uid(1)
    second = project.resource_assignments.get_by_uid(1)
    print(f"Are resource assignments equal: {first == second}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
