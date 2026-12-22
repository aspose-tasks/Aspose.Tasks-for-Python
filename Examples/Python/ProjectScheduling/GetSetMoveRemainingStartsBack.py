"""Set and read the project's move remaining starts back property.

Source: Examples/CSharp/ExPrj.cs, GetSetMoveRemainingStartsBack.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.MOVE_REMAINING_STARTS_BACK] = True
    print(f"Move Remaining Starts Back: {project[Prj.MOVE_REMAINING_STARTS_BACK]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
