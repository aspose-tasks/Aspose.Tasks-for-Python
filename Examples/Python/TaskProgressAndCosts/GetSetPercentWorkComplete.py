"""Set and read the task's percent work complete property.

Source: Examples/CSharp/ExTsk.cs, GetSetPercentWorkComplete.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.PERCENT_WORK_COMPLETE] = 10
    print(f"Percent Work Complete: {task[Tsk.PERCENT_WORK_COMPLETE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
