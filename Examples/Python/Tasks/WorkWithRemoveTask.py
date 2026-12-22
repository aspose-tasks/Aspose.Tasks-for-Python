"""Remove a task using a tree algorithm.

Source: Examples/CSharp/ExRemoveTask.cs, WorkWithRemoveTask.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.util import RemoveTask, TaskUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project1.mpp")
    task1 = project.root_task.children.add("1")
    for name in ("2", "3", "4"):
        project.root_task.children.add(name)

    tasks = list(project.root_task.select_all_child_tasks())
    print(f"Number of tasks before using the algorithm: {len(tasks)}")
    for task in tasks:
        print(f"Task Name: {task[Tsk.NAME]}")
    print()

    TaskUtils.apply(project.root_task, RemoveTask(task1), 0)

    tasks = list(project.root_task.select_all_child_tasks())
    print(f"Number of tasks after using the algorithm: {len(tasks)}")
    for task in tasks:
        print(f"Task Name: {task[Tsk.NAME]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
