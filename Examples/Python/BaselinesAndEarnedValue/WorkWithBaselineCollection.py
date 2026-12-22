"""Read and remove resource baselines.

Source: Examples/CSharp/ExBaselineCollection.cs, WorkWithBaselineCollection.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "WorkWithBaselineCollection.mpp")
    resource = project.resources.get_by_uid(1)

    print(f"Count of assignment baselines: {len(resource.baselines)}")
    print(f"Parent Resource Name: {resource.baselines.parent_resource[Rsc.NAME]}")
    for baseline in resource.baselines:
        print(f"Baseline Number: {baseline.baseline_number}")
        print(f"Cost: {baseline.cost}")
        print(f"Work: {baseline.work}")
        print(f"BCWP: {baseline.bcwp}")
        print(f"BCWS: {baseline.bcws}\n")

    print("Delete all baselines:")
    for baseline in list(resource.baselines):
        print(f"Delete baseline with name: {baseline.baseline_number}")
        resource.baselines.remove(baseline)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
