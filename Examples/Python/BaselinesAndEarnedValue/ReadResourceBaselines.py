"""Read resource baseline values.

Source: Examples/CSharp/ExResource.cs, ReadResourceBaselines.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Baselines2010.mpp")
    for resource in project.resources:
        for baseline in resource.baselines:
            print(f"BaselineNumber: {baseline.baseline_number}")
            print(f"Bcwp: {baseline.bcwp}")
            print(f"Bcws: {baseline.bcws}")
            print(f"Cost: {baseline.cost}")
            print(f"Work: {baseline.work}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
