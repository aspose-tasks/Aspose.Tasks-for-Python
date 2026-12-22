"""Set and read the project's honor constraints property.

Source: Examples/CSharp/ExPrj.cs, GetSetHonorConstraints.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.HONOR_CONSTRAINTS] = True
    print(f"Honor Constraints: {project[Prj.HONOR_CONSTRAINTS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
