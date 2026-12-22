"""Set and read the task's leveling delay property.

Source: Examples/CSharp/ExTsk.cs, GetSetLevelingDelay.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk, TimeUnitType


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.LEVELING_DELAY] = project.get_duration(1, TimeUnitType.HOUR)
    print(f"Leveling Delay: {task[Tsk.LEVELING_DELAY]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
