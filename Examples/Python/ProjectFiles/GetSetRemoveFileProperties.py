"""Set and read the project's remove file properties property.

Source: Examples/CSharp/ExPrj.cs, GetSetRemoveFileProperties.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.REMOVE_FILE_PROPERTIES] = True
    print(f"Remove File Properties: {project[Prj.REMOVE_FILE_PROPERTIES]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
