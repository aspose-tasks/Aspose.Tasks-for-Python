"""Change the type of a task link.

Source: Examples/CSharp/ExTaskLinks.cs, GetSetTaskLinkType.
"""
from pathlib import Path
from aspose.tasks import Project, TaskLinkType


def run(output_dir: Path):
    # ExStart:GetSetTaskLinkType
    project = Project()
    predecessor = project.root_task.children.add("Task 1")
    successor = project.root_task.children.add("Task 2")
    new_link = project.task_links.add(predecessor, successor)
    new_link.link_type = TaskLinkType.START_TO_START
    for link in project.task_links:
        print(f"Task Link Type: {link.link_type}")
    # ExEnd:GetSetTaskLinkType


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
