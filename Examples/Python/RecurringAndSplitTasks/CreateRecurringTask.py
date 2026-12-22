"""Create a weekly recurring task.

Source: Examples/CSharp/ExRecurringTaskParameters.cs, CreateRecurringTask.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import EndByRecurrenceRange, OperationNotSupportedError, Project, RecurringTaskParameters, TimeUnitType, WeekdayType, WeeklyRecurrencePattern, WeeklyRepetition


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    try:
        # ExStart:CreateRecurringTask
        project = Project(data_dir / "Blank2010.mpp")
        repetition = WeeklyRepetition()
        repetition.repetition_interval = 2
        repetition.week_days = WeekdayType.SUNDAY | WeekdayType.MONDAY | WeekdayType.FRIDAY
        recurrence_range = EndByRecurrenceRange()
        recurrence_range.start = datetime(2018, 7, 1, 8)
        recurrence_range.finish = datetime(2018, 7, 20, 17)
        pattern = WeeklyRecurrencePattern()
        pattern.repetition = repetition
        pattern.recurrence_range = recurrence_range
        parameters = RecurringTaskParameters()
        parameters.task_name = "Recurring task"
        parameters.duration = project.get_duration(1, TimeUnitType.DAY)
        parameters.recurrence_pattern = pattern
        parameters.ignore_resource_calendar = False
        parameters.set_calendar(project, "Standard")
        project.root_task.children.add(parameters)
        # ExEnd:CreateRecurringTask
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
