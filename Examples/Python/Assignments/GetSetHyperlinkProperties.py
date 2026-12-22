"""Demonstrate assignment hyperlink properties.

Source: Examples/CSharp/ExAsn.cs, GetSetHyperlinkProperties.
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
    assignment[Asn.HYPERLINK] = "Click to visit our site"
    assignment[Asn.HYPERLINK_ADDRESS] = "https://products.aspose.com"
    assignment[Asn.HYPERLINK_SUB_ADDRESS] = "/total/net"
    print(f"Hyperlink: {assignment[Asn.HYPERLINK]}")
    print(f"Hyperlink Address: {assignment[Asn.HYPERLINK_ADDRESS]}")
    print(f"Hyperlink Sub Address: {assignment[Asn.HYPERLINK_SUB_ADDRESS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
