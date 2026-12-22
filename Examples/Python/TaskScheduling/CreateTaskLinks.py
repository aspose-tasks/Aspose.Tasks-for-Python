"""Create and inspect task links.

Source: Examples/CSharp/ExProject.cs, CreateTaskLinks.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    # ExStart:CreateTaskLinks
    project = Project()
    pred = project.root_task.children.add("Task 1")
    succ = project.root_task.children.add("Task 2")
    project.task_links.add(pred, succ)
    for link in project.task_links:
        print(f"Predecessor Task: {link.pred_task}")
        print(f"Successor Task: {link.succ_task}")
        print(f"LagFormat: {link.lag_format}")
        print(f"LinkType: {link.link_type}")
        print(f"LinkLag: {link.link_lag}")
        print(f"CrossProjectName: {link.cross_project_name}")
        print(f"IsCrossProject: {link.is_cross_project}")
    # ExEnd:CreateTaskLinks


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
