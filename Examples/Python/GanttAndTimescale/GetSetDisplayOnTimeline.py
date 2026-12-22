"""Set and read the task's display on timeline property.

Source: Examples/CSharp/ExTsk.cs, GetSetDisplayOnTimeline.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.DISPLAY_ON_TIMELINE] = True
    print(f"Display On Timeline: {task[Tsk.DISPLAY_ON_TIMELINE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
