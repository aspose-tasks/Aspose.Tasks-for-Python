"""Set and read the resource's inactive property.

Source: Examples/CSharp/ExRsc.cs, GetSetInactive.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.INACTIVE] = True
    print(f"Inactive: {resource[Rsc.INACTIVE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
