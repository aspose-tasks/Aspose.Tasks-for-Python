"""Read assignment stop and resume dates.

Source: Examples/CSharp/ExAsn.cs, GetResourceAssignmentStopResumeDates.
"""
from pathlib import Path
from datetime import date
from aspose.tasks import Asn, Project


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "ResourceAssignmentStopResumeDates.mpp")
    for assignment in project.resource_assignments:
        for field in (Asn.STOP, Asn.RESUME):
            value = assignment[field].date()
            print("NA" if value == date(2000, 1, 1) else value)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
