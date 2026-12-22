"""Read work variance from assigned resources.

Source: Examples/CSharp/ExRsc.cs, GetResourceWorkVariance.
"""
from pathlib import Path
from aspose.tasks import Asn, Project, Rsc


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "WorkVariance.mpp")
    for assignment in project.resource_assignments:
        resource = assignment[Asn.RESOURCE]
        print(resource[Rsc.WORK_VARIANCE])
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
