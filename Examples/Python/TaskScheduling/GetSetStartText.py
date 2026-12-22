"""Set and read the task's start text property.

Source: Examples/CSharp/ExTsk.cs, GetSetStartText.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.START_TEXT] = "Start Task Text"
    print(f"Start Text: {task[Tsk.START_TEXT]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
