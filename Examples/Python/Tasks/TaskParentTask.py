"""Use the parent task to add a sibling.

Source: Examples/CSharp/ExTask.cs, TaskParentTask.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    # ExStart
    project = Project()
    parent = project.root_task.children.add("Parent")
    child1 = parent.children.add("Child1")
    child2 = child1.parent_task.children.add("Child2")
    print(f"Is the parent task equal to Parent: {child2.parent_task == parent}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
