"""Read VBA references.

Source: Examples/CSharp/ExVbaProject.cs, ReadReferencesInformation.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadReferencesInformation
    project = Project(data_dir / "VbaProject.mpp")
    print(f"Reference count {len(project.vba_project.references)}")
    for reference in project.vba_project.references:
        print(f"Identifier: {reference.lib_identifier}")
        print(f"Name: {reference.name}")
    # ExEnd:ReadReferencesInformation


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
