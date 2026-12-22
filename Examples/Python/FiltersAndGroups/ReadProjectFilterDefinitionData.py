"""Inspect task and resource filters.

Source: Examples/CSharp/ExProject.cs, ReadFilterDefinitionData.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadFilterDefinitionData
    project = Project(data_dir / "ReadFilterDefinitionData.mpp")
    task_filters = list(project.task_filters)
    print(f"Task Filters Count: {len(task_filters)}")
    item = task_filters[0]
    print(f"All Tasks: {item.name}")
    print(f"Task Item: {item.filter_type}")
    print(f"Task Filters Show In Menu: {item.show_in_menu}")
    print(f"Task filter ShowRelatedSummaryRows: {item.show_related_summary_rows}")
    resource_filters = list(project.resource_filters)
    print(f"Project.ResourceFilters count: {len(resource_filters)}")
    item = resource_filters[0]
    print(f"Resource Filter Item Type: {item.filter_type}")
    print(f"Resource filter ShowInMenu: {item.show_in_menu}")
    print(f"Resource filter ShowRelatedSummaryRows: {item.show_related_summary_rows}")
    # ExEnd:ReadFilterDefinitionData


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
