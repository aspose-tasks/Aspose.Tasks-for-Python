"""Read working hours of a calendar exception.

Source: Examples/CSharp/ExCalendarException.cs, CalendarExceptionGetWorkingTime.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "CalendarExceptions.mpp")
    calendar = project.calendars[0]
    exception = calendar.exceptions[0]
    print(f"Calendar Name: {calendar.name}")
    print(f"Calendar Exception Count: {len(calendar.exceptions)}")
    print(f"Calendar Exception Name: {exception.name}\n")

    working_time = exception.get_working_time()
    print(f"Exception Working Time: {working_time}")
    for time in exception.working_times:
        print(f"Working Time Start: {time.from_address}")
        print(f"Working Time Finish: {time.to}")
    # ExEnd
    assert working_time.total_seconds() / 3600 == 4


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
