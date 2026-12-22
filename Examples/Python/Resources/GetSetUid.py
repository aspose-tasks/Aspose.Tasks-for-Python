"""Set and read the resource's uid property.

Source: Examples/CSharp/ExRsc.cs, GetSetUid.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.UID] = 99
    print(f"Uid: {resource[Rsc.UID]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
