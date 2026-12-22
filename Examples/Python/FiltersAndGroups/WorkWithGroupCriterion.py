"""Read grouping criterion properties.

Source: Examples/CSharp/ExGroupCriterion.cs, WorkWithGroupCriterion.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithGroupCriterion
    project = Project(data_dir / "ReadGroupDefinitionData.mpp")
    print(f"Task Groups Count: {len(project.task_groups)}")
    group = list(project.task_groups)[1]
    print(f"Task Group Name: {group.name}")
    print(f"Task Group Criteria count: {len(group.group_criteria)}")
    criterion = list(group.group_criteria)[0]
    print(f"Task Criterion Field: {criterion.field.name}")
    print(f"Task Criterion GroupOn: {criterion.group_on.name}")
    print(f"Task Criterion Cell Color: {criterion.cell_color}")
    print(f"Task Criterion Font Color: {criterion.font_color}")
    print(f"Task Criterion Group Interval: {criterion.group_interval}")
    print(f"Task Criterion Start At: {criterion.start_at}")
    print(f"Task Criterion Pattern: {criterion.pattern.name}")
    print(f"Font Name: {criterion.font.font_family}")
    print(f"Font Size: {criterion.font.size}")
    print(f"Font Style: {criterion.font.style}")
    print(f"Ascending/Descending: {criterion.ascending}")
    # ExEnd:WorkWithGroupCriterion


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
