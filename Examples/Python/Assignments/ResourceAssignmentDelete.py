"""Delete a resource assignment.

Source: Examples/CSharp/ExResourceAssignment.cs, ResourceAssignmentDelete.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    resource = project.resources.add("Resource")
    assignment = project.resource_assignments.add(task, resource)
    print(f"Assignment count (before): {len(project.resource_assignments)}")
    assignment.delete()
    print(f"Assignment count (after): {len(project.resource_assignments)}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
