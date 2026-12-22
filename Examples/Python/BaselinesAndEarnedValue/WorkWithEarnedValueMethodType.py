"""Configure earned value calculation.

Source: Examples/CSharp/ExEarnedValueMethodType.cs, WorkWithEarnedValueMethodType.
"""
from pathlib import Path
from aspose.tasks import EarnedValueMethodType, Prj, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    project[Prj.DEFAULT_TASK_EV_METHOD] = EarnedValueMethodType.PERCENT_COMPLETE
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
