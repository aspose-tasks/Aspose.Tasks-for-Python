"""Display task split parts.

Source: Examples/CSharp/ExTask.cs, ViewSplitTasks.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ViewSplitTasks
    project = Project(data_dir / "ViewSplitTasks.mpp")
    task = project.root_task.children.get_by_id(4)
    for split_part in task.split_parts:
        print(f"Start: {split_part.start}\nFinish: {split_part.finish}\n")
    # ExEnd:ViewSplitTasks


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
