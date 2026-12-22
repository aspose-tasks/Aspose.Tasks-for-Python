"""Read the project save version and last saved date.

Source: Examples/CSharp/ExPrj.cs, DetermineProjectVersion.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "DetermineProjectVersion.mpp")
    print(f"Project Version : {project[Prj.SAVE_VERSION]}")
    print(f"Last Saved : {project[Prj.LAST_SAVED].date()}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
