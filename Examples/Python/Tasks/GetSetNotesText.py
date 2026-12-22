"""Set and read the task's notes text property.

Source: Examples/CSharp/ExTsk.cs, GetSetNotesText.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.NOTES_TEXT] = "Notes"
    print(f"Notes Text: {task[Tsk.NOTES_TEXT]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
