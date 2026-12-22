"""Use the product's generic list utility with Filter objects.

Source: Examples/CSharp/ExListUtils.cs, WorkWithListUtilsApply.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.util import ListUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithListUtilsApply
    class RenameAlgorithm:
        def __init__(self):
            self.current = 0

        def pre_alg(self, item, index):
            self.current += 1

        def alg(self, item, index):
            item.name = f"{item.name} {self.current}"

        def post_alg(self, item, index):
            pass

    project = Project(data_dir / "Project2003.mpp")
    filters = list(project.task_filters)
    assert len(filters) == 3
    ListUtils.apply(filters, RenameAlgorithm(), 0)
    for item in filters:
        print(f"Name: {item.name}")
        print(f"Filter Type: {item.filter_type}")
        print(f"Show In Menu: {item.show_in_menu}")
        print(f"Show Related Summary Rows: {item.show_related_summary_rows}")
        print()
    # ExEnd:WorkWithListUtilsApply


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
