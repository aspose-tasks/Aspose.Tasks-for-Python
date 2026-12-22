"""Set and read the resource's max units property.

Source: Examples/CSharp/ExRsc.cs, GetSetMaxUnits.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.MAX_UNITS] = 2
    print(f"Max Units: {resource[Rsc.MAX_UNITS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
