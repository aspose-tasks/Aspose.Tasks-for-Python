"""Modify a collection of grouping criteria.

Source: Examples/CSharp/ExGroupCriterionCollection.cs, WorkWithGroupCriterionCollection.
"""
from pathlib import Path
from aspose.tasks import Field, GroupCriterion, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithGroupCriterionCollection
    project = Project(data_dir / "ReadGroupDefinitionData.mpp")
    group = list(project.task_groups)[0]
    print(f"Print group criteria of the group '{group.name}':")
    print(f"Group criterion count: {len(group.group_criteria)}")
    for criterion in group.group_criteria:
        print(f"Field: {criterion.field.name}")
        print(f"Group On: {criterion.group_on.name}\n")
    group.group_criteria.clear()
    for criterion in list(group.group_criteria):
        group.group_criteria.remove(criterion)
    criterion = GroupCriterion()
    criterion.ascending = True
    criterion.field = Field.TASK_ACTIVE
    if criterion not in group.group_criteria:
        group.group_criteria.append(criterion)
    other_group = list(project.task_groups)[0]
    other_group.group_criteria.extend(list(group.group_criteria))
    # ExEnd:WorkWithGroupCriterionCollection


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
