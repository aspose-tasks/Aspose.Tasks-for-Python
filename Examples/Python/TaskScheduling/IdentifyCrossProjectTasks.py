"""Read task IDs for an external task.

Source: Examples/CSharp/ExTsk.cs, IdentifyCrossProjectTasks.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart:IdentifyCrossProjectTasks
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "External.mpp")
    task = project.root_task.children.get_by_uid(1)
    print(task[Tsk.ID])
    print(task[Tsk.EXTERNAL_ID])
    # ExEnd:IdentifyCrossProjectTasks


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
