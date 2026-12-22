"""Set and read the project's default finish time property.

Source: Examples/CSharp/ExPrj.cs, GetSetDefaultFinishTime.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.DEFAULT_FINISH_TIME] = datetime(2000, 1, 3, 10, 0, 0)
    print(f"Default Finish Time: {project[Prj.DEFAULT_FINISH_TIME]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
