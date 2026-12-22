"""Use the product's generic list utility with Filter objects.

Source: Examples/CSharp/ExListUtils.cs, WorkWithListUtilsFilter.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.util import ListUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithListUtilsFilter
    class FilterByIndex:
        def __init__(self, index):
            self.index = index

        def check(self, item):
            return item.index == self.index

    project = Project(data_dir / "Project2003.mpp")
    filters = list(project.task_filters)
    assert len(filters) == 3
    filtered = ListUtils.filter(filters, FilterByIndex(1))
    for item in filtered:
        print(f"Name: {item.name}")
        print(f"Filter Type: {item.filter_type}")
        print(f"Show In Menu: {item.show_in_menu}")
        print(f"Show Related Summary Rows: {item.show_related_summary_rows}")
        print()
    # ExEnd:WorkWithListUtilsFilter


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
