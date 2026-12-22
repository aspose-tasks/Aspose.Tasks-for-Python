"""Read task group definitions.

Source: Examples/CSharp/ExProject.cs, ReadTaskGroupDefinitionData.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadTaskGroupDefinitionData
    project = Project(data_dir / "ReadGroupDefinitionData.mpp")
    groups = project.task_groups
    print(f"Task Groups Count: {len(groups)}")
    group = list(groups)[1]
    print(f"Task Group Name: {group.name}")
    print(f"Task Group Criteria count: {len(group.group_criteria)}")
    criterion = list(group.group_criteria)[0]
    print(f"Field: {criterion.field}")
    print(f"GroupOn: {criterion.group_on}")
    print(f"Cell Color: {criterion.cell_color}")
    print(f"Pattern: {criterion.pattern}")
    print(f"Font Name: {criterion.font.font_family}")
    print(f"Font Size: {criterion.font.size}")
    print(f"Font Style: {criterion.font.style}")
    print(f"Ascending/Descending: {criterion.ascending}")
    # ExEnd:ReadTaskGroupDefinitionData


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
