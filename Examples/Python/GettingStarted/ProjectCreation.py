"""Create tasks, resources and assignments and save a project.

Source: Examples/CSharp/ExProject.cs, ProjectCreation.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Asn, NullableBool, Prj, Project, ResourceType, Rsc, TimeUnitType, Tsk
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:ProjectCreation
    project = Project()
    project[Prj.WORK_FORMAT] = TimeUnitType.HOUR
    project[Prj.NEW_TASKS_ARE_MANUAL] = NullableBool(False)
    for name, resource_name, resource_type, day in (
        ("Task 1", "Work Resource", ResourceType.WORK, 5),
        ("Task 2", "Cost Resource", ResourceType.COST, 6),
    ):
        task = project.root_task.children.add(name)
        task[Tsk.START] = datetime(2020, 2, day, 8)
        task[Tsk.DURATION] = project.get_duration(8, TimeUnitType.HOUR)
        task[Tsk.FINISH] = datetime(2020, 2, day, 17)
        resource = project.resources.add(resource_name)
        resource[Rsc.TYPE] = resource_type
        assignment = project.resource_assignments.add(task, resource)
        assignment[Asn.START] = datetime(2020, 2, day, 8)
        assignment[Asn.WORK] = project.get_work(8)
        assignment[Asn.FINISH] = datetime(2020, 2, day, 17)
    project.save(output_dir / "ProjectCreation_out.xml", SaveFileFormat.XML)
    # ExEnd:ProjectCreation


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
