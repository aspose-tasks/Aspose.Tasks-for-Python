"""Set the default start date for new tasks.

Source: Examples/CSharp/ExPrj.cs, PrjNewTaskStartDate.
"""
from pathlib import Path
from aspose.tasks import Project, Prj, TaskStartDateType


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.NEW_TASK_START_DATE] = TaskStartDateType.CURRENT_DATE
    print(f"New Task Start Date: {project[Prj.NEW_TASK_START_DATE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
