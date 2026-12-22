"""Set and read the task's ignore resource calendar property.

Source: Examples/CSharp/ExTsk.cs, GetSetIgnoreResourceCalendar.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.IGNORE_RESOURCE_CALENDAR] = True
    print(f"Ignore Resource Calendar: {task[Tsk.IGNORE_RESOURCE_CALENDAR]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
