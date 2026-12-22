"""Read task status as of the project status date.

Source: Examples/CSharp/ExTask.cs, GetTaskStatus.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Prj, Project, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "TaskPercentageCompletion.mpp")
    # Status calculation uses the project's status date.
    project[Prj.STATUS_DATE] = datetime(2010, 7, 9, 15)
    for task in project.enumerate_all_child_tasks():
        print(f"{task[Tsk.NAME]} - {task.status}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
