"""Set and read the task's is subproject read only property.

Source: Examples/CSharp/ExTsk.cs, GetSetIsSubprojectReadOnly.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.IS_SUBPROJECT_READ_ONLY] = True
    print(f"Is Subproject Read Only: {task[Tsk.IS_SUBPROJECT_READ_ONLY]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
