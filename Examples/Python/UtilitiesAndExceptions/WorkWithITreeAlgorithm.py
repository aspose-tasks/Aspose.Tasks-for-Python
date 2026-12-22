"""Implement a task-tree algorithm in Python.

Source: Examples/CSharp/ExITreeAlgorithm.cs, WorkWithITreeAlgorithm.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Prj, Project, ResourceType, Rsc, TimeUnitType, Tsk
from aspose.tasks.util import TaskUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    class WorkAccumulator:
        def __init__(self, project):
            self.work = project.get_work(0)

        def pre_alg(self, task, level):
            pass

        def alg(self, task, level):
            if not task[Tsk.IS_SUMMARY]:
                self.work = self.work.add(task[Tsk.WORK])

        def post_alg(self, task, level):
            pass

    project = Project(data_dir / "Project1.mpp")
    root = project.root_task.children.add("Project Management")
    summary = root.children.add("Manage iteration")
    task = summary.children.add("Acquire staff")
    task[Tsk.START] = datetime(1999, 5, 3, 9)
    task[Tsk.DURATION] = project.get_duration(8 * 14, TimeUnitType.HOUR)
    task[Tsk.FINISH] = project[Prj.CALENDAR].get_finish_date_by_start_and_work(task[Tsk.START], task[Tsk.DURATION])
    resource = project.resources.add("Project Manager")
    resource[Rsc.TYPE] = ResourceType.WORK
    project.resource_assignments.add(task, resource)
    accumulator = WorkAccumulator(project)
    TaskUtils.apply(summary, accumulator, 0)
    work = accumulator.work.to_double()
    summary[Tsk.WORK] = project.get_work(work)
    summary[Tsk.REMAINING_WORK] = project.get_work(work)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
