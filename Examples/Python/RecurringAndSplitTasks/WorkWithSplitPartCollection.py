"""Read a split part collection.

Source: Examples/CSharp/ExSplitPartCollection.cs, WorkWithSplitPartCollection.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Splits.mpp")
    task = project.root_task.children.get_by_id(1)
    print("Iterate over split parts")
    print(f"Split parts count: {len(task.split_parts)}")
    for part in task.split_parts:
        print(f"Start: {part.start}\nFinish: {part.finish}")
    print(f"Split start: {task.split_parts[0].start}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
