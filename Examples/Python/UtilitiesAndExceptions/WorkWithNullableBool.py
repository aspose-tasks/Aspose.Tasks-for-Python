"""Use nullable Boolean values.

Source: Examples/CSharp/ExNullableBool.cs, WorkWithNullableBool.
"""
from pathlib import Path
from aspose.tasks import NullableBool, Prj, Project


def run(output_dir: Path):
    # ExStart:WorkWithNullableBool
    project = Project()
    actuals_in_sync = NullableBool(False, False)
    print(f"'ActualsInSync' Value: {actuals_in_sync.value}")
    print(f"'ActualsInSync' Is Defined: {actuals_in_sync.is_defined}")
    project[Prj.ACTUALS_IN_SYNC] = actuals_in_sync
    honor_constraints = NullableBool(True)
    print(f"'HonorConstraints' ToString: {honor_constraints}")
    project[Prj.HONOR_CONSTRAINTS] = honor_constraints
    # ExEnd:WorkWithNullableBool


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
