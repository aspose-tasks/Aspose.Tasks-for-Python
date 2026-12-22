"""Configure page settings for printing.

Source: Examples/CSharp/ExPageSettings.cs, WorkWithPageSetting.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks.saving import MPPSaveOptions
from aspose.tasks.visualization import PrinterPaperSize


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart
        project = Project(data_dir / "Project2.mpp")
        settings = project.default_view.page_info.page_settings
        settings.is_portrait = True
        settings.pages_in_width = 5
        settings.pages_in_height = 7
        settings.percent_of_normal_size = 200
        settings.paper_size = PrinterPaperSize.PAPER_B4
        settings.first_page_number = 3
        options = MPPSaveOptions()
        options.write_view_data = True
        project.save(output_dir / "TestCanWritePageSettings.mpp", options)
        # ExEnd
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
