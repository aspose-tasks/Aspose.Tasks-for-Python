"""Set and read the task's is resume valid property.

Source: Examples/CSharp/ExTsk.cs, GetSetIsResumeValid.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.IS_RESUME_VALID] = True
    print(f"Is Resume Valid: {task[Tsk.IS_RESUME_VALID]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
