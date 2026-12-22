"""Create custom timephased work and cost data.

Source: Examples/CSharp/ExTimephasedData.cs, WorkWithTimephasedData.
"""
from pathlib import Path
from datetime import datetime, timedelta

from aspose.tasks import Asn, CalculationMode, Project, ResourceType, Rsc, TimephasedData, TimephasedDataType, TimeUnitType, Tsk, WorkContourType


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project1.mpp")
    project.calculation_mode = CalculationMode.NONE
    work_resource = project.resources.add("Work Resource")
    work_resource[Rsc.TYPE] = ResourceType.WORK
    cost_resource = project.resources.add("Cost Resource")
    cost_resource[Rsc.TYPE] = ResourceType.COST
    task = project.root_task.children.add("Task")
    task[Tsk.START] = datetime(2018, 1, 1, 8)
    task[Tsk.DURATION] = project.get_duration(1, TimeUnitType.DAY)
    work_assignment = project.resource_assignments.add(task, work_resource)
    work_assignment[Asn.WORK_CONTOUR] = WorkContourType.CONTOURED
    cost_assignment = project.resource_assignments.add(task, cost_resource)
    cost_assignment[Asn.WORK_CONTOUR] = WorkContourType.CONTOURED

    work_assignment.timephased_data.clear()
    cost_assignment.timephased_data.clear()
    for start, finish, hours, cost in (
        (datetime(2018, 1, 2, 8), datetime(2018, 1, 5, 17), 40, 1),
        (datetime(2018, 1, 6, 8), datetime(2018, 1, 8, 8), 0, 0),
    ):
        work_assignment.timephased_data.append(TimephasedData.create_work_timephased(
            work_assignment[Asn.UID], start, finish, timedelta(hours=hours),
            TimeUnitType.HOUR, TimephasedDataType.ASSIGNMENT_REMAINING_WORK
        ))
        cost_assignment.timephased_data.append(TimephasedData.create_cost_timephased(
            cost_assignment[Asn.UID], start, finish, cost, TimeUnitType.HOUR,
            TimephasedDataType.ASSIGNMENT_COST
        ))

    print("Print assignment timephased data:")
    for assignment in project.resource_assignments:
        print(f"Assignment UID: {assignment[Asn.UID]}")
        for td in assignment.timephased_data:
            print(f"  Uid: {td.uid}")
            print(f"  Start: {td.start}")
            print(f"  Finish: {td.finish}")
            print(f"  Type: {td.timephased_data_type}")
            print(f"  Unit: {td.unit}")
            print(f"  Value: {td.value}")
            print(f"  ValueToCost: {td.value_to_cost}")
            print(f"  ValueToDuration: {td.value_to_duration}")
            print(f"  ValueToUnits: {td.value_to_units}\n")
    project.recalculate()
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
