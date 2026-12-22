"""Set and read the project's move remaining starts forward property.

Source: Examples/CSharp/ExPrj.cs, GetSetMoveRemainingStartsForward.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.MOVE_REMAINING_STARTS_FORWARD] = True
    print(f"Move Remaining Starts Forward: {project[Prj.MOVE_REMAINING_STARTS_FORWARD]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
