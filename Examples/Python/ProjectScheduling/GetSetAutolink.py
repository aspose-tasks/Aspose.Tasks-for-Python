"""Set and read the project's autolink property.

Source: Examples/CSharp/ExPrj.cs, GetSetAutolink.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.AUTOLINK] = True
    print(f"Autolink: {project[Prj.AUTOLINK]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
