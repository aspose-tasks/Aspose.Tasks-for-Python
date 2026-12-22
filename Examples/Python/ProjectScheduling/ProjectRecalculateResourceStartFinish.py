"""Recalculate resource start and finish.

Source: Examples/CSharp/ExProject.cs, ProjectRecalculateResourceStartFinish.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Asn, CalculationMode, Project, Rsc, TimeUnitType, Tsk


def run(output_dir: Path):
    # ExStart:ProjectRecalculateResourceStartFinish
    project = Project()
    project.calculation_mode = CalculationMode.NONE
    task = project.root_task.children.add("Task")
    task[Tsk.START] = datetime(2020, 3, 26, 8)
    task[Tsk.DURATION] = project.get_duration(1, TimeUnitType.DAY)
    task[Tsk.FINISH] = datetime(2020, 3, 26, 17)
    resource = project.resources.add("Res1")
    resource[Rsc.START] = datetime(2020, 3, 26, 8)
    resource[Rsc.FINISH] = datetime(2020, 3, 26, 17)
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.START] = datetime(2020, 3, 25, 8)
    assignment[Asn.FINISH] = datetime(2020, 3, 27, 8)
    print(f"Resource Start (before): {resource[Rsc.START]}")
    print(f"Resource Finish (before): {resource[Rsc.FINISH]}")
    project.recalculate_resource_start_finish()
    print(f"Resource Start (after): {resource[Rsc.START]}")
    print(f"Resource Finish (after): {resource[Rsc.FINISH]}")
    # ExEnd:ProjectRecalculateResourceStartFinish


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
