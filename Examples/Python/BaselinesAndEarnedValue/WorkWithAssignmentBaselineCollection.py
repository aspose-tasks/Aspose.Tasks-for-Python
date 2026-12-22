"""Read and remove assignment baselines.

Source: Examples/CSharp/ExAssignmentBaselineCollection.cs, WorkWithAssignmentBaselineCollection.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "AssignmentBaseline2007.mpp")
    for assignment in project.resource_assignments:
        baselines = assignment.baselines
        print(f"Count of assignment baselines: {len(baselines)}")
        print(f"Parent Assignment: {baselines.parent_assignment}")
        for baseline in baselines:
            print(f"Baseline Start: {baseline.start}")
            print(f"Baseline Finish: {baseline.finish}")
        print()

    print("Delete all assignment baselines:")
    for assignment in project.resource_assignments:
        for baseline in list(assignment.baselines):
            assignment.baselines.remove(baseline)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
