"""Delete a task.

Source: Examples/CSharp/ExTask.cs, TaskDelete.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    # ExStart:TaskDelete
    project = Project()
    task = project.root_task.children.add("Task")
    print(f"Number of tasks: {len(project.root_task.children)}")
    task.delete()
    print(f"Number of tasks: {len(project.root_task.children)}")
    # ExEnd:TaskDelete


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
