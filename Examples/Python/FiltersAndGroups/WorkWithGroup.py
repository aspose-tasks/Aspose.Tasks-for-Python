"""Inspect task groups and their criteria.

Source: Examples/CSharp/ExGroup.cs, WorkWithGroup.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithGroup
    project = Project(data_dir / "ReadGroupDefinitionData.mpp")
    print(f"Task Groups Count: {len(project.task_groups)}")
    group = list(project.task_groups)[1]
    print(f"Task Group Uid: {group.uid}")
    print(f"Task Group Name: {group.name}")
    print(f"Is Task Group Maintain Hierarchy?: {group.maintain_hierarchy}")
    print(f"Is Task Group Show In Menu?: {group.show_in_menu}")
    print(f"Is Task Group Show Summary?: {group.show_summary}")
    print(f"Group Assignments?: {group.group_assignments}")
    print(f"Task Group Criteria count: {len(group.group_criteria)}")
    for criterion in group.group_criteria:
        print(f"Task Criterion Field: {criterion.field.name}")
        print(f"Task Criterion GroupOn: {criterion.group_on.name}")
        print(f"Task Criterion Cell Color: {criterion.cell_color}")
        print(f"Task Criterion Pattern: {criterion.pattern.name}")
        print(f"Font Name: {criterion.font.font_family}")
        print(f"Font Size: {criterion.font.size}")
        print(f"Font Style: {criterion.font.style}")
        print(f"Ascending/Descending: {criterion.ascending}")
    # ExEnd:WorkWithGroup


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
