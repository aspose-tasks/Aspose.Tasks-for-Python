"""Read default task field titles.

Source: Examples/CSharp/ExFieldHelper.cs, WorkWithGetDefaultTaskFieldTitle.
"""
from pathlib import Path
from aspose.tasks import Tsk
from aspose.tasks.util import FieldHelper


def run(output_dir: Path):
    # ExStart:WorkWithGetDefaultTaskFieldTitle
    print(f"Title for Tsk.ActualCost: {FieldHelper.get_default_task_field_title(Tsk.ACTUAL_COST.key_type)}")
    print(f"Title for Tsk.PercentWorkComplete: {FieldHelper.get_default_task_field_title(Tsk.PERCENT_WORK_COMPLETE.key_type)}")
    # ExEnd:WorkWithGetDefaultTaskFieldTitle


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
