"""Count tasks recursively.

Source: Examples/CSharp/ExTaskUtils.cs, WorkWithTaskChildrenCount.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.util import TaskUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    print(f"Number of tasks: {TaskUtils.task_children_count(project.root_task)}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
