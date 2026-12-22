"""Use the product's generic list utility with Filter objects.

Source: Examples/CSharp/ExListUtils.cs, WorkWithListUtilsFind.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.util import ListUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithListUtilsFind
    class FilterByName:
        def __init__(self, name):
            self.name = name

        def check(self, item):
            return item.name == self.name

    project = Project(data_dir / "Project2003.mpp")
    filters = list(project.task_filters)
    assert len(filters) == 3
    item = ListUtils.find(filters, FilterByName("&All Tasks"))
    assert item is not None
    print(f"Name: {item.name}")
    print(f"Filter Type: {item.filter_type}")
    print(f"Show In Menu: {item.show_in_menu}")
    print(f"Show Related Summary Rows: {item.show_related_summary_rows}")
    print()
    # ExEnd:WorkWithListUtilsFind


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
