"""Generate timephased data into a supplied list.

Source: Examples/CSharp/ExResourceAssignment.cs, ResourceAssignmentMakeTPs.
"""
from pathlib import Path
from datetime import datetime, timedelta

from aspose.tasks import Asn, Project, TimephasedDataType, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.START] = datetime(2020, 3, 30, 8)
    resource = project.resources.add("Resource")
    assignment = project.resource_assignments.add(task, resource)
    assignment[Asn.START] = datetime(2020, 4, 1, 8)
    data = []
    last_date = assignment.make_t_ps(
        assignment[Asn.START], timedelta(hours=32),
        project.calendars.get_by_name("Standard"), data, True,
        int(TimephasedDataType.ASSIGNMENT_REMAINING_WORK),
    )
    for td in data:
        print(f"Start: {td.start}")
        print(f"Finish: {td.finish}")
        print(f"TimephasedDataType: {td.timephased_data_type}\n")
    assert data, "MakeTPs must populate the supplied list"
    assert data[-1].finish == last_date
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
