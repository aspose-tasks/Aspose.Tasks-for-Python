"""Calculate and display the critical path.

Source: Examples/CSharp/ExProject.cs, CalculateCriticalPath.
"""
from pathlib import Path
from aspose.tasks import CalculationMode, Project, TaskLinkType, Tsk


def run(output_dir: Path):
    # ExStart:CalculateCriticalPath
    project = Project()
    project.calculation_mode = CalculationMode.AUTOMATIC
    task1 = project.root_task.children.add("1")
    task2 = project.root_task.children.add("2")
    project.task_links.add(task1, task2, TaskLinkType.FINISH_TO_START)
    project.root_task.children.add("3")
    for task in project.critical_path:
        print(f"{task[Tsk.ID]}  {task[Tsk.NAME]}")
        print(task[Tsk.START])
        print(f"{task[Tsk.FINISH]}\n")
    # ExEnd:CalculateCriticalPath


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
