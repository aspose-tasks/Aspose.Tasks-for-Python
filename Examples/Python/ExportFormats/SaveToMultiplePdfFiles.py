"""Render selected pages as PDF.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, SaveToMultiplePdfFiles.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:SaveToMultiplePdfFiles
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Software Development Plan.mpp")
    options = PdfSaveOptions()
    options.render_to_single_page = False
    options.pages = []
    print(f"Page Count: {options.page_count}")
    options.pages.append(1)
    options.pages.append(4)
    project.save(output_dir / "SaveToMultiplePDFFiles_out.pdf", options)
    # ExEnd:SaveToMultiplePdfFiles


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
