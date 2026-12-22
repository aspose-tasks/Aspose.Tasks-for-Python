"""Set and read the project's title property.

Source: Examples/CSharp/ExPrj.cs, GetSetTitle.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.TITLE] = "MS Project"
    print(f"Title: {project[Prj.TITLE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
