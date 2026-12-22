"""Calculate work on the intersection of task and resource calendars.

Source: Examples/CSharp/ExCalendar.cs, GetIntersectionCalendar.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Calendar, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:GetIntersectionCalendar
    project = Project(data_dir / "CalculateWorkHours.mpp")
    for assignment in project.resource_assignments:
        if assignment.resource is None:
            continue

        task_calendar = assignment.task.calendar if assignment.task.calendar is not None and not assignment.task.duration.is_estimated else None
        resource_calendar = assignment.resource.calendar if assignment.resource.calendar is not None and not assignment.task.ignore_resource_calendar else None
        if task_calendar is not None and resource_calendar is not None and task_calendar is not resource_calendar:
            assignment_calendar = Calendar.get_intersection_calendar(task_calendar, resource_calendar)
        else:
            assignment_calendar = task_calendar if task_calendar is not None else resource_calendar
        if assignment_calendar is None:
            assignment_calendar = project.calendar

        working_hours = assignment_calendar.get_working_hours(assignment.start, assignment.finish)
        print(f"Working hours for assignment '{assignment}': {working_hours}")
        date = datetime(2025, 4, 7)
        print(f"Working times for date '{date}':")
        for time in assignment_calendar.get_working_times(date):
            print(f"{time.from_address.time()} - {time.to.time()}")
    # ExEnd:GetIntersectionCalendar


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
