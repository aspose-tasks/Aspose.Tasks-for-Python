"""Find task links to external projects.

Source: Examples/CSharp/ExTaskLinks.cs, GetCrossProjectTaskLinks.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:GetCrossProjectTaskLinks
    project = Project(data_dir / "GetCrossProjectTaskLinks.mpp")
    for task_link in project.task_links:
        print(f"Task Link: {task_link}")
        if task_link.is_cross_project:
            print(task_link.cross_project_name)
    # ExEnd:GetCrossProjectTaskLinks


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
