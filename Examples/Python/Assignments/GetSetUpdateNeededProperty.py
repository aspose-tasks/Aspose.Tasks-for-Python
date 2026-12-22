"""Demonstrate assignment update needed property.

Source: Examples/CSharp/ExAsn.cs, GetSetUpdateNeededProperty.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Asn, Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task 1")
    task[Tsk.START] = datetime(2000, 1, 3, 8, 0, 0)
    task[Tsk.DURATION] = project.get_duration(8)
    resource = project.resources.add("Resource 1")
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.UPDATE_NEEDED] = True
    print(f"Update Needed: {assignment[Asn.UPDATE_NEEDED]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
