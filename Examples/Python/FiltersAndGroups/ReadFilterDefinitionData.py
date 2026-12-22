"""Read task and resource filter definitions.

Source: Examples/CSharp/ExFilter.cs, ReadFilterDefinitionData.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadFilterDefinitionData
    project = Project(data_dir / "ReadFilterDefinitionData.mpp")
    filters = list(project.task_filters)
    print(f"Task filters count: {len(filters)}")
    for item in filters:
        print(f"Uid: {item.uid}")
        print(f"Index: {item.index}")
        print(f"Name: {item.name}")
        print(f"Type: {item.filter_type.name}")
        print(f"Show In Menu: {item.show_in_menu}")
        print(f"Show Related Summary Rows: {item.show_related_summary_rows}")
    resource_filters = list(project.resource_filters)
    print(f"Project.ResourceFilters count: {len(resource_filters)}")
    print(f"Resource Filter Item Type: {resource_filters[0].filter_type.name}")
    print(f"Resource filter ShowInMenu: {resource_filters[0].show_in_menu}")
    print(f"Resource filter ShowRelatedSummaryRows: {resource_filters[0].show_related_summary_rows}")
    # ExEnd:ReadFilterDefinitionData


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
