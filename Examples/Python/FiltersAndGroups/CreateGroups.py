"""Create task and resource groups with custom styles.

Source: Examples/CSharp/ExGroup.cs, CreateGroups.
"""
from pathlib import Path
import sys
from aspose.tasks import BackgroundPattern, Field, Group, GroupCriterion, GroupOn, OperationNotSupportedError, Project
from aspose.tasks.types import Color
from aspose.tasks.visualization import FontDescriptor, FontStyles
from aspose.tasks.saving import MPPSaveOptions

# Allow this example to run independently of run_examples.py.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from system_fonts import DEFAULT_SYSTEM_FONT, CUSTOM_SYSTEM_FONT


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:CreateGroups
        project = Project()
        group = Group()
        group.name = "My new task group"
        group.maintain_hierarchy = True
        group.show_summary = True
        criterion = GroupCriterion()
        criterion.field = Field.TASK_DURATION1
        criterion.font = FontDescriptor(DEFAULT_SYSTEM_FONT, 13, FontStyles.ITALIC)
        criterion.group_on = GroupOn.DURATION_MINUTES
        criterion.start_at = 5
        criterion.group_interval = 3.0
        criterion.pattern = BackgroundPattern.DARK_DIAGONAL_LEFT
        group.group_criteria.append(criterion)
        criterion2 = GroupCriterion()
        criterion2.field = Field.TASK_PERCENT_COMPLETE
        criterion2.font = FontDescriptor(CUSTOM_SYSTEM_FONT, 17, FontStyles.ITALIC | FontStyles.BOLD)
        criterion2.group_on = GroupOn.PCT199
        criterion2.pattern = BackgroundPattern.LIGHT_DITHER
        criterion2.cell_color = Color.green
        criterion2.font_color = Color.red
        group.group_criteria.append(criterion2)
        group.group_assignments = True
        project.task_groups.append(group)
        
        group = Group()
        group.name = "My new resource group"
        group.maintain_hierarchy = True
        group.show_summary = True
        criterion = GroupCriterion()
        criterion.field = Field.RESOURCE_DURATION1
        criterion.font = FontDescriptor(DEFAULT_SYSTEM_FONT, 11, FontStyles.BOLD)
        criterion.group_on = GroupOn.DURATION_HOURS
        criterion.start_at = 1
        criterion.group_interval = 2.0
        criterion.pattern = BackgroundPattern.DARK_DIAGONAL_LEFT
        group.group_criteria.append(criterion)
        criterion2 = GroupCriterion()
        criterion2.field = Field.RESOURCE_COST
        criterion2.font = FontDescriptor(CUSTOM_SYSTEM_FONT, 12, FontStyles.ITALIC | FontStyles.BOLD)
        criterion2.group_on = GroupOn.INTERVAL
        criterion2.start_at = 1.0
        criterion2.group_interval = 10.0
        criterion2.pattern = BackgroundPattern.LIGHT_DITHER
        criterion2.cell_color = Color.magenta
        criterion2.font_color = Color.red
        group.group_criteria.append(criterion2)
        group.group_assignments = True
        project.resource_groups.append(group)
        options = MPPSaveOptions()
        options.write_groups = True
        project.save(output_dir / "output_CreateGroup.mpp", options)
        # ExEnd:CreateGroups
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
