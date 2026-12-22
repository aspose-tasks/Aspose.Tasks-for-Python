"""Copy and modify group collections.

Source: Examples/CSharp/ExGroupCollection.cs, ReadTaskGroupDefinitionData.
"""
from pathlib import Path
from aspose.tasks import Field, Group, GroupCriterion, Prj, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadTaskGroupDefinitionData
    project = Project(data_dir / "ReadGroupDefinitionData.mpp")
    print(f"Print task groups of {project[Prj.NAME]} project:")
    print(f"Task Group Count: {len(project.task_groups)}")
    for group in project.task_groups:
        print(f"Name: {group.name}")
        print(f"Show In Menu: {group.show_in_menu}\n")
    print(f"Project resource group count: {len(project.resource_groups)}")
    for group in project.resource_groups:
        print(f"Resource group Name: {group.name}")
        print(f"Resource group ShowInMenu: {group.show_in_menu}")
    other_project = Project(data_dir / "Blank2010.mpp")
    other_project.task_groups.clear()
    # The built-in "&No Group" entry has no criteria and is not an addable group.
    for group in project.task_groups:
        if len(group.group_criteria) == 0:
            print(f"Skip built-in group without criteria: {group.name}")
            continue
        other_project.task_groups.append(group)
    custom_group = Group()
    custom_group.name = "Custom Group"
    custom_group.show_in_menu = True
    # A user-defined group must contain at least one grouping criterion.
    criterion = GroupCriterion()
    criterion.field = Field.TASK_NAME
    custom_group.group_criteria.append(criterion)
    if custom_group not in other_project.task_groups:
        other_project.task_groups.append(custom_group)
    for group in list(other_project.task_groups):
        other_project.task_groups.remove(group)
    # ExEnd:ReadTaskGroupDefinitionData


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
