"""Calculate split-task finish dates for different durations.

Source: Examples/CSharp/ExCalendar.cs, CalculateSplitTaskFinishDate.
"""
from pathlib import Path
from datetime import timedelta

from aspose.tasks import Project, Prj, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:CalculateSplitTaskFinishDate
    project = Project(data_dir / "SplitTaskFinishDate.mpp")
    task = project.root_task.children.get_by_uid(4)
    calendar = project[Prj.CALENDAR]
    for hours in (8, 16, 24, 28, 32, 46, 61, 75, 80, 120, 150):
        finish = calendar.get_task_finish_date_from_duration(task, timedelta(hours=hours))
        print(f"Start Date: {task[Tsk.START].date()}\n+ Duration {hours} hours\nFinish Date: {finish}")
    # ExEnd:CalculateSplitTaskFinishDate


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
