"""Read Primavera baseline projects and compare activity budgets.

Source: Examples/CSharp/ExPrimaveraRead.cs, ReadBaselineProjects.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "BaselineProjects.xml")
    properties = project.primavera_properties
    print(f"Current baseline project uid: {properties.current_baseline_project_id}")
    for baseline in properties.baseline_projects:
        print(f"Baseline project: uid: {baseline[Prj.UID]}, name: '{baseline[Prj.NAME]}'")
    baseline1 = properties.baseline_projects[1]
    task = next(task for task in project.enumerate_all_child_tasks() if task.activity_id == "A1000")
    baseline_task = next(task for task in baseline1.enumerate_all_child_tasks() if task.activity_id == "A1000")
    print(f"Task budgeted total cost: {task.primavera_properties.budgeted_total_cost}")
    print(f"Task baseline budgeted total cost: {baseline_task.primavera_properties.budgeted_total_cost}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
