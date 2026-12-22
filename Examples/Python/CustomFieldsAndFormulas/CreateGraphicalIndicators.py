"""Create graphical indicators using numeric criteria.

Source: Examples/CSharp/ExGraphicalIndicators.cs, CreateGraphicalIndicators.
"""
from pathlib import Path
from decimal import Decimal
from aspose.tasks import ExtendedAttributeDefinition, ExtendedAttributeTask, FilterComparisonType, GraphicalIndicatorCriteria, GraphicalIndicatorCriteriaType, GraphicalIndicatorCriteriaValue, GraphicalIndicatorsInfo, Project
from aspose.tasks.saving import SaveFileFormat
from aspose.tasks import OperationNotSupportedError


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:CreateGraphicalIndicators
    try:
        project = Project()
        definition = ExtendedAttributeDefinition.create_task_definition(ExtendedAttributeTask.NUMBER1, "Number field")
        project.extended_attributes.append(definition)
        definition.graphical_indicator = GraphicalIndicatorsInfo()
        indicator = definition.graphical_indicator
        row_type = GraphicalIndicatorCriteriaType.SUMMARY_ROWS
        criteria1 = GraphicalIndicatorCriteria(row_type, FilterComparisonType.IS_LESS_THAN, 2, GraphicalIndicatorCriteriaValue(Decimal("100")))
        criteria2 = GraphicalIndicatorCriteria(row_type, FilterComparisonType.IS_WITHIN, 4, GraphicalIndicatorCriteriaValue(Decimal("101")), GraphicalIndicatorCriteriaValue(Decimal("1000")))
        criteria3 = GraphicalIndicatorCriteria(row_type, FilterComparisonType.IS_ANY_VALUE, 4, None)
        for criterion in (criteria1, criteria2, criteria3):
            indicator.criteria.append(criterion)
        indicator.project_summary_inherit_from_non_summary_rows = True
        indicator.summary_rows_inherit_from_non_summary_rows = True
        indicator.show_data_values_in_tooltip = False
        project.save(output_dir / "CreateGraphicalIndicators_out.mpp", SaveFileFormat.MPP)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd:CreateGraphicalIndicators


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
