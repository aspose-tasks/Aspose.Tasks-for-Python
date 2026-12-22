"""Schedule a project from its finish date and calculate the critical path.

Source: Examples/CSharp/ExPrj.cs, RescheduleProjectFromFinishDate.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Prj, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.SCHEDULE_FROM_START] = False
    project[Prj.FINISH_DATE] = datetime(2020, 1, 1)
    project.recalculate()
    for task in project.critical_path:
        print(task[Tsk.ID])
        print(task[Tsk.NAME])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
