"""Read and modify the page legend.

Source: Examples/CSharp/ExPageLegend.cs, WorkWithPageLegend.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:WorkWithPageLegend
        project = Project(data_dir / "Blank2010.mpp")
        legend = project.default_view.page_info.legend
        for name in ("left_text", "left_image", "centered_text", "centered_image", "right_text", "right_image", "legend_on", "width"):
            print(f"{name}: {getattr(legend, name)}")
        legend.left_text = "New Left Text"
        project.save(output_dir / "WorkWithPageLegend_out.mpp", SaveFileFormat.MPP)
        # ExEnd:WorkWithPageLegend
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
