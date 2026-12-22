"""Set and read the resource's active directory guid property.

Source: Examples/CSharp/ExRsc.cs, GetSetActiveDirectoryGuid.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.ACTIVE_DIRECTORY_GUID] = "8aede269-c574-4a8b-aa74-32bc877a2aef"
    print(f"Active Directory Guid: {resource[Rsc.ACTIVE_DIRECTORY_GUID]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
