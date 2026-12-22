"""Modify and copy outline masks.

Source: Examples/CSharp/ExOutlineMaskCollection.cs, WorkWithOutlineMaskCollection.
"""
from pathlib import Path
from aspose.tasks import MaskType, OutlineMask, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "OutlineValues2010.mpp")
    masks = project.outline_codes[0].masks
    masks.clear()
    mask = OutlineMask()
    mask.type = MaskType.CHARACTERS
    wrong = OutlineMask()
    wrong.type = MaskType.NULL
    masks.append(mask)
    masks.insert(0, wrong)
    masks[masks.index(mask)].length = 2
    del masks[masks.index(wrong)]
    for item in masks:
        print(f"Length: {item.length}\nLevel: {item.level}\nSeparator: {item.separator}\nType: {item.type}")
    other = Project(data_dir / "OutlineValues2010.mpp")
    for item in list(masks):
        if item not in other.outline_codes[0].masks:
            other.outline_codes[0].masks.append(item)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
