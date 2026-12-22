"""Update completed work and reschedule remaining work.

Source: Examples/CSharp/ExProject.cs, UpdateProjectAndRescheduleUncompletedWork.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project, Prj, Tsk, TaskLinkType, TimeUnitType
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:UpdateProjectAndRescheduleUncompletedWork
    project = Project()
    project[Prj.START_DATE] = datetime(2014, 1, 27, 8)
    tasks = [project.root_task.children.add(f"Task {i}") for i in range(1, 11)]
    for task, hours in zip(tasks, (None, 16, 24, 16, 16, None, 24, 16, 16, None)):
        if hours is not None:
            task[Tsk.DURATION] = project.get_duration(hours, TimeUnitType.HOUR)
    for index in (0, 1, 2, 3, 5, 6, 7, 8):
        link = project.task_links.add(tasks[index], tasks[index + 1], TaskLinkType.FINISH_TO_START)
        if index == 1:
            link.link_lag = 4800
    for task in tasks[5:]:
        task[Tsk.IS_MANUAL] = True
    project.save(output_dir / "RescheduleUncompletedWork_not updated_out.xml", SaveFileFormat.XML)
    project.update_project_work_as_complete(datetime(2014, 1, 28, 17), False, [tasks[9]])
    project.save(output_dir / "RescheduleUncompletedWork_specific_updated_out.xml", SaveFileFormat.XML)
    project.update_project_work_as_complete(datetime(2014, 1, 28, 17), False)
    project.save(output_dir / "RescheduleUncompletedWork_updated_out.xml", SaveFileFormat.XML)
    project.reschedule_uncompleted_work_to_start_after(datetime(2014, 2, 8, 8), [tasks[9]])
    project.save(output_dir / "RescheduleUncompletedWork_specific_rescheduled_out.xml", SaveFileFormat.XML)
    project.reschedule_uncompleted_work_to_start_after(datetime(2014, 2, 7, 8))
    project.save(output_dir / "RescheduleUncompletedWork_rescheduled_out.xml", SaveFileFormat.XML)
    # ExEnd:UpdateProjectAndRescheduleUncompletedWork


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
