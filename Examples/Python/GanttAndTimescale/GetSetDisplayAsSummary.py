"""Set and read the task's display as summary property.

Source: Examples/CSharp/ExTsk.cs, GetSetDisplayAsSummary.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.DISPLAY_AS_SUMMARY] = True
    print(f"Display As Summary: {task[Tsk.DISPLAY_AS_SUMMARY]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
