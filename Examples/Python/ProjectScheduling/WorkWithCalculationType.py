"""Configure calculation and rollup types for extended attributes.

Source: Examples/CSharp/ExCalculationType.cs, WorkWithCalculationType.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import (
    CalculationType, ExtendedAttributeDefinition, ExtendedAttributeTask,
    Project, RollupType, SummaryRowsCalculationType, TimeUnitType, Tsk,
)


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.START] = datetime(2020, 4, 16, 8)
    task[Tsk.DURATION] = project.get_duration(1, TimeUnitType.DAY)

    # Calculate leaf and summary task values using a formula.
    calculation = ExtendedAttributeDefinition.create_task_definition(ExtendedAttributeTask.DATE5, None)
    calculation.calculation_type = CalculationType.FORMULA
    calculation.summary_rows_calculation_type = SummaryRowsCalculationType.USE_FORMULA
    calculation.formula = "[stARt]"
    project.extended_attributes.append(calculation)

    # Calculate summary task values using the average rollup.
    lookup = ExtendedAttributeDefinition.create_task_definition(ExtendedAttributeTask.COST1, None)
    lookup.summary_rows_calculation_type = SummaryRowsCalculationType.ROLLUP
    lookup.rollup_type = RollupType.AVERAGE
    project.extended_attributes.append(lookup)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
