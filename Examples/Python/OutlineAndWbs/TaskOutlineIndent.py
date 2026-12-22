"""Indent a task.

Source: Examples/CSharp/ExTask.cs, TaskOutlineIndent.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    parent = project.root_task.children.add("Parent")
    task = project.root_task.children.add("Task")
    print(f"Outline Level: {parent[Tsk.OUTLINE_LEVEL]}")
    print(f"Outline Level: {task[Tsk.OUTLINE_LEVEL]}\n")
    task.outline_indent()
    print(f"Outline Level: {parent[Tsk.OUTLINE_LEVEL]}")
    print(f"Outline Level: {task[Tsk.OUTLINE_LEVEL]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
