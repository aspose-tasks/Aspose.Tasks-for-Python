"""Set and read the resource's available from property.

Source: Examples/CSharp/ExRsc.cs, GetSetAvailableFrom.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.AVAILABLE_FROM] = datetime(2020, 4, 10, 8, 0, 0)
    print(f"Available From: {resource[Rsc.AVAILABLE_FROM]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
