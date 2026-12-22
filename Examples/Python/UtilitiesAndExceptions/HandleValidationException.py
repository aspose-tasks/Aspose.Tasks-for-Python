"""Handle invalid recurring task parameters.

Source: Examples/CSharp/ExValidationException.cs, HandleValidationException.
"""
from pathlib import Path
from aspose.tasks import Project, RecurringTaskParameters, TimeUnitType, ValidationException


def run(output_dir: Path):
    # ExStart
    try:
        project = Project()
        parameters = RecurringTaskParameters()
        parameters.task_name = "t1"
        parameters.duration = project.get_duration(1, TimeUnitType.DAY)
        parameters.recurrence_pattern = None
        project.root_task.children.add(parameters)
    except ValidationException as error:
        print("Message:")
        print(error)
        if error.__cause__ is not None:
            print("Inner exception message:")
            print(error.__cause__)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
