"""Set and read the resource's created property.

Source: Examples/CSharp/ExRsc.cs, GetSetCreated.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.CREATED] = datetime(2020, 4, 10, 8, 0, 0)
    print(f"Created: {resource[Rsc.CREATED]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
