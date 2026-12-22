"""Catch a task validation exception during recalculation.

Source: Examples/CSharp/ExTaskValidationException.cs, TestTaskValidationException.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import CalculationMode, Project, TaskValidationException, Tsk


def run(output_dir: Path):
    # ExStart
    try:
        project = Project()
        project.calculation_mode = CalculationMode.NONE
        task = project.root_task.children.add("Task")
        task[Tsk.START] = datetime(2017, 6, 19, 8)
        task[Tsk.DURATION] = project.get_duration(1)
        task[Tsk.FINISH] = datetime(2017, 6, 18, 17)
        project.recalculate(True)
    except TaskValidationException as error:
        print(error)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
