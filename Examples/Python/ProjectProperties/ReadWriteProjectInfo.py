"""Set and read project information.

Source: Examples/CSharp/ExPrj.cs, ReadWriteProjectInfo.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "WriteProjectInfo.mpp")
    project[Prj.AUTHOR] = "Author"
    project[Prj.LAST_AUTHOR] = "Last Author"
    project[Prj.REVISION] = 15
    project[Prj.KEYWORDS] = "MSP Aspose"
    project[Prj.COMMENTS] = "Comments"
    print(project[Prj.AUTHOR])
    print(project[Prj.LAST_AUTHOR])
    print(project[Prj.REVISION])
    print(project[Prj.KEYWORDS])
    print(project[Prj.COMMENTS])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
