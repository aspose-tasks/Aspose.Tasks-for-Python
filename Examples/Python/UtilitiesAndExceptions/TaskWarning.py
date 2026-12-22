"""Read a task schedule warning.

Source: Examples/CSharp/ExTsk.cs, TaskWarning.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "schedule-conflict.mpp")
    task = project.root_task.children.get_by_id(1)
    print(task[Tsk.WARNING])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
