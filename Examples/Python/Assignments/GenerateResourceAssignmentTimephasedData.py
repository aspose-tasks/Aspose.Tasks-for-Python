"""Generate timephased data for different assignment work contours.

Source: Examples/CSharp/ExAsn.cs, GenerateResourceAssignmentTimephasedData.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Asn, Prj, Project, TimeUnitType, Tsk, WorkContourType


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.START_DATE] = datetime(2000, 1, 3, 8)
    project[Prj.FINISH_DATE] = datetime(2000, 1, 7, 17)
    task = project.root_task.children.add("Task")
    task[Tsk.START] = datetime(2000, 1, 3, 8)
    task[Tsk.DURATION] = project.get_duration(8, TimeUnitType.HOUR)
    task[Tsk.FINISH] = datetime(2000, 1, 3, 17)
    resource = project.resources.add("Resource")
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.START] = datetime(2000, 1, 3, 8)
    assignment[Asn.WORK] = project.get_work(8)
    assignment[Asn.FINISH] = datetime(2000, 1, 3, 17)
    for label, contour in (("Flat", None), ("Turtle", WorkContourType.TURTLE),
                           ("BackLoaded", WorkContourType.BACK_LOADED),
                           ("FrontLoaded", WorkContourType.FRONT_LOADED),
                           ("Bell", WorkContourType.BELL), ("EarlyPeak", WorkContourType.EARLY_PEAK),
                           ("LatePeak", WorkContourType.LATE_PEAK), ("DoublePeak", WorkContourType.DOUBLE_PEAK)):
        print(f"{label} contour")
        if contour is not None:
            assignment[Asn.WORK_CONTOUR] = contour
        for data in task.get_timephased_data(project[Prj.START_DATE], project[Prj.FINISH_DATE]):
            print(f"{data.start.date()} {data.value}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
