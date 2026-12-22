"""Set and read the resource's assignment owner guid property.

Source: Examples/CSharp/ExRsc.cs, GetSetAssignmentOwnerGuid.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.ASSIGNMENT_OWNER_GUID] = "aad9ac22-9f06-4196-906b-916acebcc1c2"
    print(f"Assignment Owner Guid: {resource[Rsc.ASSIGNMENT_OWNER_GUID]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
