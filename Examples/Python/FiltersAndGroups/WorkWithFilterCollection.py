"""Copy, add and remove filters.

Source: Examples/CSharp/ExFilterCollection.cs, WorkWithFilterCollection.
"""
from pathlib import Path
from aspose.tasks import Filter, Prj, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "ReadFilterDefinitionData.mpp")
    print(f"Print task filters of {project[Prj.NAME]} project:")
    print(f"Task Filters Count: {len(project.task_filters)}")
    for item in project.task_filters:
        print(f"All Tasks: {item.name}")
        print(f"Task Item: {item.filter_type.name}")
        print(f"Task Filters Show In Menu: {item.show_in_menu}")
        print(f"Task filter ShowRelatedSummaryRows: {item.show_related_summary_rows}\n")
    print(f"Project.ResourceFilters count: {len(project.resource_filters)}")
    for item in project.resource_filters:
        print(f"Resource Filter Item Type: {item.filter_type.name}")
        print(f"Resource filter ShowInMenu: {item.show_in_menu}")
        print(f"Resource filter ShowRelatedSummaryRows: {item.show_related_summary_rows}")

    other_project = Project(data_dir / "Blank2010.mpp")
    other_project.task_filters.clear()
    other_project.task_filters.extend(list(project.task_filters))
    custom_filter = Filter()
    custom_filter.name = "Custom Filter"
    custom_filter.show_in_menu = True
    custom_filter.show_related_summary_rows = True
    if custom_filter not in other_project.task_filters:
        other_project.task_filters.append(custom_filter)
    for item in list(other_project.task_filters):
        other_project.task_filters.remove(item)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
