"""Read project version and last save date.

Source: Examples/CSharp/ExProject.cs, DetermineProjectVersion.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:DetermineProjectVersion
    project = Project(data_dir / "DetermineProjectVersion.mpp")
    print(f"Project Version: {project[Prj.SAVE_VERSION]}")
    print(f"Last Saved: {project[Prj.LAST_SAVED].date()}")
    # ExEnd:DetermineProjectVersion


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
