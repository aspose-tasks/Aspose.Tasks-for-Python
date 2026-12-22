"""Set and read the project's project externally edited property.

Source: Examples/CSharp/ExPrj.cs, GetSetProjectExternallyEdited.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.PROJECT_EXTERNALLY_EDITED] = True
    print(f"Project Externally Edited: {project[Prj.PROJECT_EXTERNALLY_EDITED]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
