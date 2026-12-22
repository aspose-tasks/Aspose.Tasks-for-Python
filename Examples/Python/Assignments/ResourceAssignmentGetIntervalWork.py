"""Calculate hourly assignment work.

Source: Examples/CSharp/ExResourceAssignment.cs, ResourceAssignmentGetIntervalWork.
"""
from pathlib import Path
from datetime import timedelta

from aspose.tasks import Asn, Project, TimephasedDataType


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "BaselineTD2010_3.mpp")
    assignment = project.resource_assignments.get_by_uid(2)
    hour = assignment[Asn.START]
    while hour <= assignment[Asn.FINISH]:
        work = assignment.get_timephased_work(hour, hour + timedelta(hours=1), TimephasedDataType.ASSIGNMENT_WORK)
        print(f"{hour} : {work.total_seconds() / 3600:.2f}")
        hour += timedelta(hours=1)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
