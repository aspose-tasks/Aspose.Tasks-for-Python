"""Set and read the task's earned value method property.

Source: Examples/CSharp/ExTsk.cs, GetSetEarnedValueMethod.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk, EarnedValueMethodType


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.EARNED_VALUE_METHOD] = EarnedValueMethodType.PERCENT_COMPLETE
    print(f"Earned Value Method: {task[Tsk.EARNED_VALUE_METHOD]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
