"""Create and save a task filter.

Source: Examples/CSharp/ExFilter.cs, AddFilterToProject.
"""
from pathlib import Path
from aspose.tasks import Field, Filter, FilterComparisonType, FilterCriteria, ItemType, Project, OperationNotSupportedError
from aspose.tasks.saving import MPPSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart
        project = Project()
        project.task_filters.clear()
        project.resource_filters.clear()
        item = Filter()
        item.name = "New Task Filter"
        item.filter_type = ItemType.TASK_ITEM
        item.show_in_menu = True
        item.show_related_summary_rows = True
        item.criteria = FilterCriteria()
        criterion = FilterCriteria()
        criterion.field = Field.TASK_NUMBER13
        criterion.test = FilterComparisonType.IS_LESS_THAN
        criterion.values[0] = 34.3
        # Verify that the value is stored by the product, not just in a Python copy.
        if criterion.values[0] != 34.3:
            raise AssertionError("FilterCriteria.values does not retain item assignment; the current Python API returns a copy.")
        item.criteria.criteria_rows.append(criterion)
        project.task_filters.append(item)
        options = MPPSaveOptions()
        options.write_filters = True
        project.save(output_dir / "output_new_filter.mpp", options)
        # ExEnd
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
