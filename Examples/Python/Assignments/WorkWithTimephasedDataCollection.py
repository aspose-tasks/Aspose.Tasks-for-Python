"""Filter, copy and modify a timephased data collection.

Source: Examples/CSharp/ExTimephasedDataCollection.cs, WorkWithTimephasedDataCollection.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Asn, Project, ResourceType, Rsc, TimephasedData, TimephasedDataType, TimeUnitType, Tsk, WorkContourType


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project1.mpp")
    assignments = []
    for number in (1, 2):
        resource = project.resources.add(f"Resource {number}")
        resource[Rsc.TYPE] = ResourceType.WORK
        task = project.root_task.children.add(f"Task {number}")
        task[Tsk.START] = datetime(2019, 11, 11, 8)
        task[Tsk.DURATION] = project.get_duration(24, TimeUnitType.HOUR)
        task[Tsk.WORK] = project.get_duration(3, TimeUnitType.HOUR)
        task[Tsk.FINISH] = datetime(2019, 11, 13, 17)
        assignment = project.resource_assignments.add(task, resource)
        assignment[Asn.START] = datetime(2019, 11, 11, 8)
        assignment[Asn.WORK] = project.get_duration(3, TimeUnitType.HOUR)
        assignment[Asn.FINISH] = datetime(2019, 11, 13, 17)
        assignments.append(assignment)

    assignment, assignment2 = assignments
    assignment[Asn.WORK_CONTOUR] = WorkContourType.CONTOURED
    collection = assignment.timephased_data
    collection.clear()

    def make_data(day, value="PT1H0M0S"):
        td = TimephasedData()
        td.start = datetime(2019, 11, day, 8)
        td.finish = datetime(2019, 11, day, 9)
        td.uid = assignment[Asn.UID]
        td.unit = TimeUnitType.HOUR
        td.value = value
        td.timephased_data_type = TimephasedDataType.ASSIGNMENT_REMAINING_WORK
        return td

    collection.append(make_data(11))
    data = [make_data(12), make_data(13)]
    collection.extend(data)
    print("Print filtered tds:")
    filtered = collection.select_between_start_and_finish(
        TimephasedDataType.ASSIGNMENT_REMAINING_WORK, datetime(2019, 11, 11), datetime(2019, 11, 13)
    )
    assert len(filtered) == 2
    for td in filtered:
        print(f"Start: {td.start}")
        print(f"Finish: {td.finish}")
        print(f"Timephased Data Type: {td.timephased_data_type}\n")
    print("--------------------------\n")
    wrong = make_data(13, "PT0H0M1S")
    collection.append(wrong)
    if wrong in collection:
        collection.remove(wrong)
    collection.extend(data)
    print("Print all timephased items:")
    print(f"Timephased data count: {len(collection)}")
    for td in collection:
        print(f"Start: {td.start}")
        print(f"Finish: {td.finish}")
        print(f"Timephased Data Type: {td.timephased_data_type}\n")
    # Copy the collection into a Python list, then add to another assignment.
    copied = list(collection)
    assignment2.timephased_data.clear()
    assignment2.timephased_data.extend(copied)
    for td in list(collection):
        collection.remove(td)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
