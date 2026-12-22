"""Set and read the resource's start property.

Source: Examples/CSharp/ExRsc.cs, GetSetStart.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.START] = datetime(2020, 4, 10, 8, 0, 0)
    print(f"Start: {resource[Rsc.START]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
