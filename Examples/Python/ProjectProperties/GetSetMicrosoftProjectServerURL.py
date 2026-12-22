"""Set and read the project's microsoft project server u r l property.

Source: Examples/CSharp/ExPrj.cs, GetSetMicrosoftProjectServerURL.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.MICROSOFT_PROJECT_SERVER_URL] = True
    print(f"Microsoft Project Server U R L: {project[Prj.MICROSOFT_PROJECT_SERVER_URL]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
