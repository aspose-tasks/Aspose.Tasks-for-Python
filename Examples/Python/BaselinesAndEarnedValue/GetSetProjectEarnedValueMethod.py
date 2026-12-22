"""Set and read the project's earned value method property.

Source: Examples/CSharp/ExPrj.cs, GetSetEarnedValueMethod.
"""
from pathlib import Path
from aspose.tasks import Project, Prj, EarnedValueMethodType


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.EARNED_VALUE_METHOD] = EarnedValueMethodType.PHYSICAL_PERCENT_COMPLETE
    print(f"Earned Value Method: {project[Prj.EARNED_VALUE_METHOD]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
