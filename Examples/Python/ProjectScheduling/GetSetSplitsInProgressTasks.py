"""Set and read the project's splits in progress tasks property.

Source: Examples/CSharp/ExPrj.cs, GetSetSplitsInProgressTasks.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.SPLITS_IN_PROGRESS_TASKS] = True
    print(f"Splits In Progress Tasks: {project[Prj.SPLITS_IN_PROGRESS_TASKS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
