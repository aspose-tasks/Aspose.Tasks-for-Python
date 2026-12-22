"""Compare VBA references by their names.

Source: Examples/CSharp/ExVbaReference.cs, VbaReferenceEquals.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "VbaProject.mpp")
    reference1, reference2 = list(project.vba_project.references)[:2]
    print(f"VBA reference 1 Name: {reference1.name}")
    print(f"VBA reference 2 Name: {reference2.name}")
    print(f"Are references equal: {reference1 == reference2}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
