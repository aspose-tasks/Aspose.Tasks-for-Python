"""Create WBS codes and save the project.

Source: Examples/CSharp/ExWbsCodeMask.cs, CreateWbsCodeMask.
"""
from pathlib import Path
from aspose.tasks import Project, WBSCodeDefinition, WBSCodeMask, WBSSequence
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:CreateWbsCodeMask
    project = Project()
    definition = WBSCodeDefinition()
    project.wbs_code_definition = definition
    definition.generate_wbs_code = True
    definition.verify_uniqueness = True
    definition.code_prefix = "CRS-"
    masks = definition.code_mask_collection
    for length, sequence in ((2, WBSSequence.ORDERED_NUMBERS), (1, WBSSequence.ORDERED_UPPERCASE_LETTERS)):
        mask = WBSCodeMask()
        mask.length = length
        mask.separator = "-"
        mask.sequence = sequence
        masks.append(mask)
    task = project.root_task.children.add("Task 1")
    task.children.add("Task 2")
    project.recalculate()
    print(f"Number of WBS masks: {len(masks)}")
    for index, mask in enumerate(masks, 1):
        print(f"WBS Mask #{index}: Level->{mask.level}")
    project.save(output_dir / "AddWBSCodes_out.xml", SaveFileFormat.XML)
    # ExEnd:CreateWbsCodeMask


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
