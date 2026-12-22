"""Create recurring tasks using working days.

Source: Examples/CSharp/ExDailyWorkRepetition.cs, WorkWithDailyWorkRepetition.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import (
    DailyRecurrencePattern, DailyWorkRepetition, EndAfterRecurrenceRange,
    Project, RecurringTaskParameters, TimeUnitType, Tsk,
)


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project1.mpp")
    recurrence_range = EndAfterRecurrenceRange()
    recurrence_range.start = datetime(2018, 1, 1, 8)
    recurrence_range.occurrence_number = 9
    repetition = DailyWorkRepetition()
    repetition.repetition_interval = 1
    pattern = DailyRecurrencePattern()
    pattern.recurrence_range = recurrence_range
    pattern.repetition = repetition
    parameters = RecurringTaskParameters()
    parameters.task_name = "New recurrent task"
    parameters.recurrence_pattern = pattern
    parameters.duration = project.get_duration(1, TimeUnitType.HOUR)
    parameters.set_calendar(project, "Standard")
    task = project.root_task.children.add(parameters)
    task[Tsk.START] = datetime(2020, 4, 27, 8)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
