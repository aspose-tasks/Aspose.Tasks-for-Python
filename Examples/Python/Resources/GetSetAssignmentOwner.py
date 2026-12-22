"""Set and read the resource's assignment owner property.

Source: Examples/CSharp/ExRsc.cs, GetSetAssignmentOwner.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.ASSIGNMENT_OWNER] = "John"
    print(f"Assignment Owner: {resource[Rsc.ASSIGNMENT_OWNER]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
