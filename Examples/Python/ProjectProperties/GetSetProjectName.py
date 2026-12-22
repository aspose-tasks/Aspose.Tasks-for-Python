"""Set and read the project's project name property.

Source: Examples/CSharp/ExPrj.cs, GetSetProjectName.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Blank2010.mpp")
    project[Prj.NAME] = "Custom Project Name"
    print(f"Project name: {project[Prj.NAME]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
