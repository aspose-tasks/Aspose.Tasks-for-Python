"""Set and read the task's is marked property.

Source: Examples/CSharp/ExTsk.cs, GetSetIsMarked.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.IS_MARKED] = True
    print(f"Is Marked: {task[Tsk.IS_MARKED]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
