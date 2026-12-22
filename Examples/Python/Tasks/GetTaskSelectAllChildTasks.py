"""Iterate recursively over child tasks.

Source: Examples/CSharp/ExTask.cs, GetTaskSelectAllChildTasks.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task 1")
    task.children.add("Task 2")
    for task in project.root_task.select_all_child_tasks():
        print(f"{task[Tsk.ID]} {task[Tsk.NAME]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
