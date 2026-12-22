"""Set and read the project's company property.

Source: Examples/CSharp/ExPrj.cs, GetSetCompany.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.COMPANY] = "Aspose"
    print(f"Company: {project[Prj.COMPANY]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
