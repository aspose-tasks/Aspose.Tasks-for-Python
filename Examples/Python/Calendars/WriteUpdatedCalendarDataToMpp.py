"""Write updated calendar exceptions to MPP.

Source: Examples/CSharp/ExCalendar.cs, WriteUpdatedCalendarDataToMpp.
"""
from pathlib import Path
from datetime import datetime, timedelta

from aspose.tasks import Project, Calendar, CalendarException, OperationNotSupportedError, Prj, WorkingTime
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:WriteUpdatedCalendarDataToMPP
        project = Project(data_dir / "project_update_test.mpp")
        calendar = project.calendars.get_by_name("Standard")
        Calendar.make_standard_calendar(calendar)
        calendar.name = "Test calendar"
        now = datetime.now()
        exception = CalendarException()
        exception.name = "Exception 1"
        exception.from_date = now
        exception.to_date = now + timedelta(days=2)
        exception.day_working = True
        for start, finish in ((9, 13), (14, 19), (20, 21)):
            exception.working_times.add(WorkingTime(start, finish))
        calendar.exceptions.append(exception)
        exception2 = CalendarException()
        exception2.name = "Exception 2"
        exception2.from_date = now + timedelta(days=7)
        exception2.to_date = exception2.from_date
        exception2.day_working = False
        calendar.exceptions.append(exception2)
        project[Prj.CALENDAR] = calendar
        project.save(output_dir / "WriteUpdatedCalendarDataToMPP_out.mpp", SaveFileFormat.MPP)
        # ExEnd:WriteUpdatedCalendarDataToMPP
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
