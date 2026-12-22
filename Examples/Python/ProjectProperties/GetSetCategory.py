"""Set and read the project's category property.

Source: Examples/CSharp/ExPrj.cs, GetSetCategory.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.CATEGORY] = "Special"
    print(f"Category: {project[Prj.CATEGORY]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
