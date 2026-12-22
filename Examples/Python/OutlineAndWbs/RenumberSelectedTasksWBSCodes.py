"""Renumber selected WBS codes.

Source: Examples/CSharp/ExProject.cs, RenumberSelectedTasksWBSCodes.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:RenumberSelectedTasksWBSCodes
    project = Project(data_dir / "RenumberExample.mpp")
    tasks = list(project.root_task.select_all_child_tasks())
    print("WBS codes before:")
    for task in tasks:
        print(f'"{task[Tsk.WBS]}"; ')
    project.renumber_wbs_code([1, 2, 3])
    print("\nWBS codes after:")
    for task in tasks:
        print(f'"{task[Tsk.WBS]}"; ')
    # ExEnd:RenumberSelectedTasksWBSCodes


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
