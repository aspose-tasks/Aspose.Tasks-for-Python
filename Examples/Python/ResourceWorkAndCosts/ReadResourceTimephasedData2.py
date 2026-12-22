"""Read regular and baseline timephased data.

Source: Examples/CSharp/ExResource.cs, ReadResourceTimephasedData2.
"""
from pathlib import Path
from datetime import datetime

from decimal import Decimal

from aspose.tasks import BaselineType, Project, Rsc, TimephasedDataType, Tsk


def run(output_dir: Path):
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.START] = datetime(2020, 4, 1, 8)
    task[Tsk.DURATION] = project.get_duration(1)
    task[Tsk.FINISH] = datetime(2020, 4, 1, 17)
    resource = project.resources.add("Resource")
    resource.standard_rate = Decimal("34.5")
    project.resource_assignments.add(task, resource)

    # ExStart
    resource[Rsc.WORK] = resource.parent_project.get_work(2)
    project.set_baseline(BaselineType.BASELINE)
    for title, kind in (
        ("Regular work timephased data", TimephasedDataType.RESOURCE_WORK),
        ("Regular cost timephased data", TimephasedDataType.RESOURCE_COST),
    ):
        print(f"{title}:")
        for td in resource.get_timephased_data(task[Tsk.START], task[Tsk.FINISH], kind):
            print(f"[{td.timephased_data_type}] {td.start} - {td.finish}, {td.value}")
    print("Baseline timephased data:")
    for td in list(resource.baselines)[0].timephased_data:
        print(f"[{td.timephased_data_type}] {td.start} - {td.finish}, {td.value}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
