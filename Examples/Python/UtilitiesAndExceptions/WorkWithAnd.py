"""Combine task filter conditions.

Source: Examples/CSharp/ExAnd.cs, WorkWithAnd.
"""
from pathlib import Path
from aspose.tasks import Project, Task, Tsk
from aspose.tasks.util import And, ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    class SummaryCondition:
        def check(self, task):
            return task[Tsk.IS_SUMMARY]

    class NotNullCondition:
        def check(self, task):
            return not task[Tsk.IS_NULL].value

    project = Project(data_dir / "Project2.mpp")
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    condition = And[Task](SummaryCondition(), NotNullCondition())
    print("Filtered tasks:")
    for task in collector.tasks:
        if condition.check(task):
            print(f" Name: {task[Tsk.NAME]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
