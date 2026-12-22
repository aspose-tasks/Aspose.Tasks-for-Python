"""Create recurring tasks using calendar days and a 24-hour calendar.

Source: Examples/CSharp/ExDailyCalendarRepetition.cs, WorkWithDailyWorkRepetition.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import (
    Calendar, DailyCalendarRepetition, DailyRecurrencePattern, EndByRecurrenceRange,
    OperationNotSupportedError, Project, RecurringTaskParameters, TimeUnitType,
)
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart
        project = Project(data_dir / "Project1.mpp")
        calendar = project.calendars.add("24 Hours")
        Calendar.make_24_hour_calendar(calendar)
        repetition = DailyCalendarRepetition()
        repetition.repetition_interval = 1
        recurrence_range = EndByRecurrenceRange()
        recurrence_range.start = datetime(2018, 7, 2)
        recurrence_range.finish = datetime(2018, 7, 8, 16)
        pattern = DailyRecurrencePattern()
        pattern.repetition = repetition
        pattern.recurrence_range = recurrence_range
        parameters = RecurringTaskParameters()
        parameters.task_name = "t1"
        parameters.duration = project.get_duration(1, TimeUnitType.DAY)
        parameters.recurrence_pattern = pattern
        parameters.set_calendar(project, "24 Hours")
        project.root_task.children.add(parameters)
        project.save(output_dir / "CanAddRecurringTask_Days_CalendarDays_24h_Test_out.mpp", SaveFileFormat.MPP)
        # ExEnd
    except OperationNotSupportedError as error:
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
