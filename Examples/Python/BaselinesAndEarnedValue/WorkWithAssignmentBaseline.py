"""Inspect and compare assignment baselines.

Source: Examples/CSharp/ExAssignmentBaseline.cs, WorkWithAssignmentBaseline.
"""
from pathlib import Path
from aspose.tasks import BaselineType, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "AssignmentBaseline2007.mpp")
    project.set_baseline(BaselineType.BASELINE)
    for assignment in project.resource_assignments:
        for baseline in assignment.baselines:
            print(f"Baseline Start: {baseline.start}")
            print(f"Baseline Finish: {baseline.finish}")
            print(f"Baseline Number: {baseline.baseline_number}")
            print(f"Bcwp: {baseline.bcwp}")
            print(f"Bcws: {baseline.bcws}")
            print(f"Cost: {baseline.cost}")
            print(f"Work: {baseline.work}")
            if baseline.timephased_data is not None:
                for td in baseline.timephased_data:
                    print(f"TD Start: {td.start}")
                    print(f"TD Finish: {td.finish}")
                    print(f"TD Timephased Data Type: {td.timephased_data_type}\n")
            print()
        print()

    assn1 = project.resource_assignments.get_by_uid(5)
    assn2 = project.resource_assignments.get_by_uid(7)
    baseline1 = list(assn1.baselines)[0]
    baseline2 = list(assn2.baselines)[0]
    print(f"Are baselines equal: {baseline1 == baseline2}")
    print(f"Is baseline 1 less than baseline 2: {baseline1 < baseline2}")
    print(f"Assignment baseline 1 hashcode: {hash(baseline1)}")
    print(f"Assignment baseline 2 hashcode: {hash(baseline2)}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
