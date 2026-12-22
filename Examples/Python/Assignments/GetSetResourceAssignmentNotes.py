"""Set and read resource assignment notes.

Source: Examples/CSharp/ExAsn.cs, GetSetResourceAssignmentNotes.
"""
from pathlib import Path
from aspose.tasks import Asn, Project


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "UpdateResourceAssignment.mpp")
    task = project.root_task.children.get_by_id(1)
    resource = project.resources.get_by_id(1)
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.NOTES_TEXT] = "Newly added assignment"
    print(f"Notes text: {assignment[Asn.NOTES_TEXT]}")
    print(f"Notes RTF: {assignment[Asn.NOTES_RTF]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
