"""Demonstrate assignment cost rate table type properties.

Source: Examples/CSharp/ExAsn.cs, GetSetCostRateTableTypeProperties.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Asn, Project, RateType, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task 1")
    task[Tsk.START] = datetime(2000, 1, 3, 8, 0, 0)
    task[Tsk.DURATION] = project.get_duration(8)
    resource = project.resources.add("Resource 1")
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.COST_RATE_TABLE_TYPE] = RateType.B
    print(f"Cost Rate Table Type: {assignment[Asn.COST_RATE_TABLE_TYPE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
