"""Read resource group definitions.

Source: Examples/CSharp/ExProject.cs, ReadResourceGroupDefinitionData.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadResourceGroupDefinitionData
    project = Project(data_dir / "ReadGroupDefinitionData.mpp")
    groups = project.resource_groups
    print(f"Resource Groups Count: {len(groups)}")
    for group in groups:
        print(f"Resource Group Name: {group.name}")
        print(f"Resource Group Criteria count: {len(group.group_criteria)}")
        for criterion in group.group_criteria:
            print(f"Field: {criterion.field}")
            print(f"GroupOn: {criterion.group_on}")
            print(f"Cell Color: {criterion.cell_color}")
            print(f"Pattern: {criterion.pattern}")
            print(f"Font Name: {criterion.font.font_family}")
            print(f"Font Size: {criterion.font.size}")
            print(f"Font Style: {criterion.font.style}")
            print(f"Ascending/Descending: {criterion.ascending}")
    # ExEnd:ReadResourceGroupDefinitionData


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
