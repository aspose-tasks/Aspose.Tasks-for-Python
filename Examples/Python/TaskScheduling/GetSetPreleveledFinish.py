"""Set and read the task's preleveled finish property.

Source: Examples/CSharp/ExTsk.cs, GetSetPreleveledFinish.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.PRELEVELED_FINISH] = datetime(2020, 4, 10, 8, 0, 0)
    print(f"Preleveled Finish: {task[Tsk.PRELEVELED_FINISH]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
