"""Read VBA reference identifiers and names.

Source: Examples/CSharp/ExVbaReference.cs, WorkWithVbaReference.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "VbaProject.mpp")
    references = project.vba_project.references
    print(f"Reference count {len(references)}")
    for reference in references:
        print(f"Identifier: {reference.lib_identifier}")
        print(f"Name: {reference.name}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
