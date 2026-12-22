"""Use the task's parent project.

Source: Examples/CSharp/ExTask.cs, TaskParentProject.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Parent")
    task[Tsk.DURATION] = task.parent_project.get_duration(1)
    print(task[Tsk.DURATION])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
