"""Read Primavera activity and assignment properties.

Source: Examples/CSharp/ExPrimaveraRead.cs, ReadPrimaveraXmlFileAndAccessPrimaveraSpecificProperties.
"""
from pathlib import Path
from aspose.tasks import Asn, PrimaveraReadOptions, Project, Rsc, Tsk


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    options = PrimaveraReadOptions()
    options.project_uid = 3883
    project = Project(data_dir / "PrimaveraProject.xml", options)
    for task in project.enumerate_all_child_tasks():
        print(f"Task '{task[Tsk.NAME]}'")
        properties = task.primavera_properties
        if task[Tsk.IS_SUMMARY]:
            print(f"WBS Sequence number: {properties.sequence_number}")
        else:
            print(f"Task ActivityId: {properties.activity_id}")
        print(f"Activity Type: {properties.activity_type}")
        print(f"Duration Type: {properties.duration_type}")
        print(f"Percent Complete Type: {properties.percent_complete_type}")
        print(f"Original Duration: {task[Tsk.DURATION].time_span.total_seconds() / 3600:.2f}")
        hours = (task[Tsk.ACTUAL_DURATION].time_span + task[Tsk.REMAINING_DURATION].time_span).total_seconds() / 3600
        print(f"At Complete Duration: {hours:.2f}")
        print(f"Duration % Complete: {properties.duration_percent_complete}")
        print(f"Physical % Complete: {properties.physical_percent_complete}")
        print(f"Task RemainingEarlyStart: {properties.remaining_early_start}")
        print(f"Task RemainingEarlyFinish: {properties.remaining_early_finish}")
        print("Labor Units:")
        print(properties.actual_labor_units, properties.actual_non_labor_units,
              properties.remaining_labor_units, properties.remaining_non_labor_units, sep=", ")
        print("Actual costs:")
        print(f"{properties.actual_expense_cost}, {properties.actual_labor_cost}, "
              f"{properties.actual_material_cost}, {properties.actual_nonlabor_cost}, Total: {properties.actual_total_cost}")
        print("Constraints:")
        print(f"Primary: {properties.primary_constraint_type}, {properties.primary_constraint_date}")
        print(f"Secondary: {properties.secondary_constraint_type}, {properties.secondary_constraint_date}")
        print(f"Units % Complete: {properties.units_percent_complete}")
        for assignment in task.assignments:
            resource = assignment[Asn.RESOURCE]
            if resource is None:
                continue
            print(f"Resource Assignment for resource '{resource[Rsc.NAME]}':")
            print(f"Start: {assignment[Asn.START]}")
            print(f"Finish: {assignment[Asn.FINISH]}")
            print(f"Assignment budgeted units: {assignment.primavera_properties.budgeted_units}")
            print(f"Assignment budgeted cost: {assignment.primavera_properties.budgeted_cost}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
