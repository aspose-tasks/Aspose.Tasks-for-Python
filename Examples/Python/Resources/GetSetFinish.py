"""Set and read the resource's finish property.

Source: Examples/CSharp/ExRsc.cs, GetSetFinish.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.FINISH] = datetime(2020, 4, 10, 8, 0, 0)
    print(f"Finish: {resource[Rsc.FINISH]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
