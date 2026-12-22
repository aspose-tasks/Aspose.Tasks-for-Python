"""Set and read the task's finish text property.

Source: Examples/CSharp/ExTsk.cs, GetSetFinishText.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.FINISH_TEXT] = "Not A Finish"
    print(f"Finish Text: {task[Tsk.FINISH_TEXT]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
