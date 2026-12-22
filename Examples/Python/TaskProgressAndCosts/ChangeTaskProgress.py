"""Change task progress and inspect completion fields.

Source: Examples/CSharp/ExTsk.cs, ChangeTaskProgress.
"""
from pathlib import Path
from aspose.tasks import CalculationMode, Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    print(f"Project Calculation mode is Automatic: {project.calculation_mode == CalculationMode.AUTOMATIC}")
    task = project.root_task.children.add("Task")
    task[Tsk.DURATION] = project.get_duration(2)
    task[Tsk.PERCENT_COMPLETE] = 50
    for task in project.root_task.children:
        print(task[Tsk.PERCENT_COMPLETE])
        print(task[Tsk.PERCENT_WORK_COMPLETE])
        print(task[Tsk.PHYSICAL_PERCENT_COMPLETE])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
