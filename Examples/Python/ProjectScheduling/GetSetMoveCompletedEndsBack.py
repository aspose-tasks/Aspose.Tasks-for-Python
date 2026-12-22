"""Set and read the project's move completed ends back property.

Source: Examples/CSharp/ExPrj.cs, GetSetMoveCompletedEndsBack.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.MOVE_COMPLETED_ENDS_BACK] = True
    print(f"Move Completed Ends Back: {project[Prj.MOVE_COMPLETED_ENDS_BACK]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
