"""Set and read the task's physical percent complete property.

Source: Examples/CSharp/ExTsk.cs, GetSetPhysicalPercentComplete.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.PHYSICAL_PERCENT_COMPLETE] = 10
    print(f"Physical Percent Complete: {task[Tsk.PHYSICAL_PERCENT_COMPLETE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
