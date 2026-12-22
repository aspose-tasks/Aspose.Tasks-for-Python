"""Set and read the project's move completed ends forward property.

Source: Examples/CSharp/ExPrj.cs, GetSetMoveCompletedEndsForward.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.MOVE_COMPLETED_ENDS_FORWARD] = True
    print(f"Move Completed Ends Forward: {project[Prj.MOVE_COMPLETED_ENDS_FORWARD]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
