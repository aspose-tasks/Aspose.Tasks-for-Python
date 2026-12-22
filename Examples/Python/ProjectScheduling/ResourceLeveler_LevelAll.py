"""Level all resources and clear leveling.

Source: Examples/CSharp/ExResourceLeveling.cs, ResourceLeveler_LevelAll.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.leveling import ResourceLeveler
from aspose.tasks import OperationNotSupportedError


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        data_dir = Path(__file__).resolve().parents[2] / "Data"
        project = Project(data_dir / "Software Development Plan.mpp")
        result = ResourceLeveler.level_all(project)
        for task in result.affected_tasks:
            print(f"Task affected by the leveling operation: {task[Tsk.NAME]}")
        project.save(output_dir / "Software Development Plan.leveled.mpp")
        ResourceLeveler.clear_leveling(project)
        print("Leveling cleared")
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
