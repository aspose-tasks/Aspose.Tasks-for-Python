"""Set and read the project's uid property.

Source: Examples/CSharp/ExPrj.cs, GetSetUid.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.UID] = "1234"
    print(f"Uid: {project[Prj.UID]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
