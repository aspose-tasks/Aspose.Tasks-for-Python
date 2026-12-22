"""Recalculate resource identifiers and dates.

Source: Examples/CSharp/ExProject.cs, ProjectRecalculateResourceFields.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Asn, CalculationMode, Project, Rsc, TimeUnitType, Tsk


def run(output_dir: Path):
    # ExStart:ProjectRecalculateResourceFields
    project = Project()
    project.calculation_mode = CalculationMode.NONE
    task = project.root_task.children.add("Task")
    task[Tsk.START] = datetime(2020, 3, 26, 8)
    task[Tsk.DURATION] = project.get_duration(1, TimeUnitType.DAY)
    task[Tsk.FINISH] = datetime(2020, 3, 26, 17)
    resources = []
    for name, uid, start_day, finish_day in (("Res1", 2, 25, 27), ("Res2", 1, 24, 24)):
        resource = project.resources.add(name)
        resource[Rsc.ID] = uid
        resource[Rsc.START] = datetime(2020, 3, 26, 8)
        resource[Rsc.FINISH] = datetime(2020, 3, 26, 17)
        assignment = project.resource_assignments.add(task, resource)
        assignment[Asn.START] = datetime(2020, 3, start_day, 8)
        assignment[Asn.FINISH] = datetime(2020, 3, finish_day, 17)
        resources.append(resource)

    for index, resource in enumerate(resources, 1):
        print(f"Resource {index} Id (before): {resource[Rsc.ID]}")
        print(f"Resource {index} Start (before): {resource[Rsc.START]}")
        print(f"Resource {index} Finish (before): {resource[Rsc.FINISH]}")
    project.recalculate_resource_fields()
    for index, resource in enumerate(resources, 1):
        print(f"Resource {index} Id (after): {resource[Rsc.ID]}")
        print(f"Resource {index} Start (after): {resource[Rsc.START]}")
        print(f"Resource {index} Finish (after): {resource[Rsc.FINISH]}")
    # ExEnd:ProjectRecalculateResourceFields


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
