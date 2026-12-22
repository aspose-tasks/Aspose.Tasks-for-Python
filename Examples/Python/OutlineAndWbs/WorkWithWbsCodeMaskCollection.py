"""Modify and copy WBS masks.

Source: Examples/CSharp/ExWBSCodeMaskCollection.cs, WorkWithWbsCodeMaskCollection.
"""
from pathlib import Path
from aspose.tasks import Project, WBSCodeDefinition, WBSCodeMask, WBSSequence, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    definition = WBSCodeDefinition()
    project.wbs_code_definition = definition
    definition.generate_wbs_code = True
    definition.verify_uniqueness = True
    definition.code_prefix = "CRS-"
    masks = definition.code_mask_collection
    masks.clear()
    for length, sequence in ((2, WBSSequence.ORDERED_NUMBERS), (1, WBSSequence.ORDERED_UPPERCASE_LETTERS)):
        mask = WBSCodeMask()
        mask.length = length
        mask.separator = "-"
        mask.sequence = sequence
        masks.append(mask)
    task = project.root_task.children.add("Task 1")
    task.children.add("Task 2")
    project.recalculate()
    print(f"WBS Code mask's count: {len(masks)}")
    for mask in masks:
        print(f"Length: {mask.length}\nLevel: {mask.level}\nSeparator: {mask.separator}\nSequence: {mask.sequence}\n")
    for task in project.root_task.select_all_child_tasks():
        print(f"Task name: {task[Tsk.NAME]}\nTask WBS code: {task[Tsk.WBS]}")
    mask2 = list(masks)[1]
    masks.remove(mask2)
    assert mask2 not in masks, "WBS code mask wasn't removed."
    other = Project()
    other_definition = WBSCodeDefinition()
    other.wbs_code_definition = other_definition
    other_definition.generate_wbs_code = True
    other_definition.verify_uniqueness = True
    other_definition.code_prefix = "CRS-"
    other_definition.code_mask_collection.extend(list(masks))
    for mask in other_definition.code_mask_collection:
        print(f"Length: {mask.length}\nLevel: {mask.level}\nSeparator: {mask.separator}\nSequence: {mask.sequence}\n")
    task = other.root_task.children.add("Other task 1")
    task.children.add("Other task 2")
    other.recalculate()
    for task in other.root_task.select_all_child_tasks():
        print(f"Task name: {task[Tsk.NAME]}\nTask WBS code: {task[Tsk.WBS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
