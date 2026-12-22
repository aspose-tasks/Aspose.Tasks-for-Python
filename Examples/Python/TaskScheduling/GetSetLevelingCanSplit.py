"""Set and read the task's leveling can split property.

Source: Examples/CSharp/ExTsk.cs, GetSetLevelingCanSplit.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.LEVELING_CAN_SPLIT] = True
    print(f"Leveling Can Split: {task[Tsk.LEVELING_CAN_SPLIT]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
