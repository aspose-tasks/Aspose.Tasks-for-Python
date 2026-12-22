"""Set and read the project's baseline for earned value property.

Source: Examples/CSharp/ExPrj.cs, GetSetBaselineForEarnedValue.
"""
from pathlib import Path
from aspose.tasks import Project, Prj, BaselineType


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.BASELINE_FOR_EARNED_VALUE] = BaselineType.BASELINE
    print(f"Baseline For Earned Value: {project[Prj.BASELINE_FOR_EARNED_VALUE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
