"""Define a calendar exception by occurrence count.

Source: Examples/CSharp/ExCalendarException.cs, AddCalendarExceptionByOccurrences.
"""
from pathlib import Path
from aspose.tasks import CalendarException, CalendarExceptionType, Month, Project


def run(output_dir: Path):
    # ExStart:AddCalendarExceptionByOccurrences
    project = Project()
    calendar = project.calendars.add("Calendar1")
    exception = CalendarException()
    exception.entered_by_occurrences = True
    exception.occurrences = 5
    exception.type = CalendarExceptionType.YEARLY_BY_DAY
    exception.month_day = 22
    exception.month = Month.APRIL
    calendar.exceptions.append(exception)
    # ExEnd:AddCalendarExceptionByOccurrences


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
