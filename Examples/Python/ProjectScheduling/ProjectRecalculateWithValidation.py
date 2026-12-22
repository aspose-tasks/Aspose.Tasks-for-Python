"""Recalculate a project with post-validation.

Source: Examples/CSharp/ExProject.cs, ProjectRecalculateWithValidation.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project, TaskValidationException, Tsk


def run(output_dir: Path):
    # ExStart:ProjectRecalculateWithValidation
    project = Project()
    task = project.root_task.children.add("t1")
    task[Tsk.COMMITMENT_START] = datetime(2017, 6, 19, 8)
    task[Tsk.COMMITMENT_FINISH] = datetime(2017, 6, 18, 17)
    try:
        project.recalculate(True)
    except TaskValidationException as error:
        print(error)
    # ExEnd:ProjectRecalculateWithValidation


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
