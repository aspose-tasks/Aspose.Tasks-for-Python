"""Set and read the project's guid property.

Source: Examples/CSharp/ExPrj.cs, GetSetGuid.
"""
from pathlib import Path
from uuid import UUID
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.GUID] = UUID("efcc0d63-d8e0-4a34-9f3e-9f973f50238a")
    print(f"Guid: {project[Prj.GUID]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
