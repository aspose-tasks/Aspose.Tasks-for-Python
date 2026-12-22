"""Set assignment work using the parent project's units.

Source: Examples/CSharp/ExResourceAssignment.cs, ResourceAssignmentParentProject.
"""
from pathlib import Path
from aspose.tasks import Asn, Project


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    resource = project.resources.add("Resource")
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.WORK] = resource.parent_project.get_work(1)
    print(assignment[Asn.WORK])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
