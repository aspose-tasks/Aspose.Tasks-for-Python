"""Generate remaining work timephased data.

Source: Examples/CSharp/ExResourceAssignment.cs, ReadWriteTimephasedData.
"""
from pathlib import Path
from datetime import datetime

from decimal import Decimal

from aspose.tasks import Asn, BaselineType, TimephasedDataType, NullableBool, Prj, Project, Rsc, Tsk, WorkContourType


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadWriteTimephasedData
    project = Project(data_dir / "ReadWriteTimephasedData.mpp")
    project[Prj.START_DATE] = datetime(2013, 10, 30, 9)
    project[Prj.NEW_TASKS_ARE_MANUAL] = NullableBool(False)
    task = project.root_task.children.add("Task")
    task[Tsk.DURATION] = project.get_duration(6)
    resource = project.resources.add("Rsc")
    resource[Rsc.STANDARD_RATE] = Decimal("10")
    resource[Rsc.OVERTIME_RATE] = Decimal("15")
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.STOP] = datetime.min
    assignment[Asn.RESUME] = datetime.min
    assignment[Asn.WORK_CONTOUR] = WorkContourType.BACK_LOADED
    project.set_baseline(BaselineType.BASELINE)
    task[Tsk.PERCENT_COMPLETE] = 50
    data = list(assignment.get_timephased_data(
        assignment[Asn.START], assignment[Asn.FINISH], TimephasedDataType.ASSIGNMENT_REMAINING_WORK
    ))
    print(len(data))
    for td in data:
        print(td.value)
    # ExEnd:ReadWriteTimephasedData


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
