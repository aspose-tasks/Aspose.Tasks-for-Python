"""Calculate common working days and task-calendar hours.

Source: Examples/CSharp/ExCalendar.cs, CalculateWorkHours.
"""
from pathlib import Path
from datetime import timedelta

from aspose.tasks import Project, Rsc, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:CalculateWorkHours
    project = Project(data_dir / "CalculateWorkHours.mpp")
    task = project.root_task.children.get_by_id(1)
    resource = project.resources.get_by_uid(1)
    task_calendar = task[Tsk.CALENDAR]
    resource_calendar = resource[Rsc.CALENDAR]
    date = task[Tsk.START]
    finish = task[Tsk.FINISH]
    duration = timedelta()
    days = 0
    while date < finish:
        if task_calendar.is_day_working(date) and resource_calendar.is_day_working(date):
            working_time = task_calendar.get_working_hours(date)
            duration += working_time
            if working_time > timedelta():
                days += 1
        date += timedelta(days=1)
    print(f"Duration in Minutes = {duration.total_seconds() / 60}")
    print(f"Duration in Hours = {duration.total_seconds() / 3600}")
    print(f"Duration in Days = {days}")
    # ExEnd:CalculateWorkHours


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
