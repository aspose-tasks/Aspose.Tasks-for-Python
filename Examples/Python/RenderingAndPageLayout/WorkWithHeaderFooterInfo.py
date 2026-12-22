"""Read page headers and footers.

Source: Examples/CSharp/ExHeaderFooterInfo.cs, WorkWithHeaderFooterInfo.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadHeaderFooterInfo
    project = Project(data_dir / "Blank2010.mpp")
    info = project.default_view.page_info
    for label, section in (("Header", info.header), ("Footer", info.footer)):
        for position in ("left", "centered", "right"):
            for field in ("text", "image", "image_size"):
                print(f"{label} {position} {field}: {getattr(section, position + '_' + field)}")
        print()
    # ExEnd:WorkWithHeaderFooterInfo


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
