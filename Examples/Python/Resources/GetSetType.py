"""Set and read the resource's type property.

Source: Examples/CSharp/ExRsc.cs, GetSetType.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc, ResourceType


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.TYPE] = ResourceType.WORK
    print(f"Type: {resource[Rsc.TYPE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
