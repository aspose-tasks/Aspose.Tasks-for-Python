"""Create tasks using a recurrence pattern.

Source: Examples/CSharp/ExYearlyRecurrencePattern.cs, WorkWithYearlyRecurrencePattern.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import ByYearDayRepetition, YearlyRecurrencePattern, EndByRecurrenceRange, Month, OperationNotSupportedError, Project, RecurringTaskParameters, TimeUnitType
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart
        project = Project(data_dir / "Project1.mpp")
        repetition = ByYearDayRepetition()
        repetition.day_position = 1
        repetition.month = Month.JULY
        recurrence_range = EndByRecurrenceRange()
        recurrence_range.start = datetime(2018, 7, 1, 8)
        recurrence_range.finish = datetime(2019, 7, 1, 17)
        pattern = YearlyRecurrencePattern()
        pattern.repetition = repetition
        pattern.recurrence_range = recurrence_range
        parameters = RecurringTaskParameters()
        parameters.task_name = "t1"
        parameters.duration = project.get_duration(1, TimeUnitType.DAY)
        parameters.recurrence_pattern = pattern
        project.root_task.children.add(parameters)
        project.save(output_dir / "WorkWithYearlyRecurrencePattern_out.mpp", SaveFileFormat.MPP)
        # ExEnd
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
