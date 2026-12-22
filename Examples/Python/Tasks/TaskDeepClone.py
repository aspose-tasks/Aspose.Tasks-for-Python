"""Clone a task.

Source: Examples/CSharp/ExTask.cs, TaskDeepClone.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    # ExStart:TaskDeepClone
    project = Project()
    original = project.root_task.children.add("Task")
    clone = original.clone()
    print(f"Are tasks equal: {clone == original}")
    # ExEnd:TaskDeepClone


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
