"""Set and read the project's timescale finish property.

Source: Examples/CSharp/ExPrj.cs, GetSetTimescaleFinish.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.TIMESCALE_FINISH] = datetime(2020, 4, 10, 9, 0, 0)
    print(f"Timescale Finish: {project[Prj.TIMESCALE_FINISH]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
