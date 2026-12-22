"""Assign a resource to a task.

Source: Examples/CSharp/ExProject.cs, CreateResourceAssignments.
"""
from pathlib import Path
from aspose.tasks import OperationNotSupportedError, Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:CreateResourceAssignments
        project = Project()
        task = project.root_task.children.add("Task")
        resource = project.resources.add("Rsc")
        project.resource_assignments.add(task, resource)
        # ExEnd:CreateResourceAssignments
        project.save(output_dir / "CreateResourceAssignments_out.pdf", SaveFileFormat.PDF)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
