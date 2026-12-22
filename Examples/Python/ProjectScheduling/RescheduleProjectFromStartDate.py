"""Recalculate a project from its start date.

Source: Examples/CSharp/ExProject.cs, RescheduleProjectFromStartDate.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Prj, Project, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:RescheduleProjectFromStartDate
    project = Project(data_dir / "Project2.mpp")
    project[Prj.SCHEDULE_FROM_START] = True
    project[Prj.START_DATE] = datetime(2014, 1, 1)
    project.recalculate()
    for task in project.critical_path:
        print(task[Tsk.ID])
        print(task[Tsk.NAME])
    # ExEnd:RescheduleProjectFromStartDate


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
