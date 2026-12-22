"""Set and read the project's template property.

Source: Examples/CSharp/ExPrj.cs, GetSetTemplate.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.TEMPLATE] = "Custom Template"
    print(f"Template: {project[Prj.TEMPLATE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
