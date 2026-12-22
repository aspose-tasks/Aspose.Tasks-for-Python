"""Set and read the resource's can level property.

Source: Examples/CSharp/ExRsc.cs, GetSetCanLevel.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.CAN_LEVEL] = True
    print(f"Can Level: {resource[Rsc.CAN_LEVEL]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
