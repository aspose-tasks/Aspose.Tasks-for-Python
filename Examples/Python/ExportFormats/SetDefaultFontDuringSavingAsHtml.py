"""Set the default rendering font for HTML.

Source: Examples/CSharp/SavingOptions/ExHtmlSaveOptions.cs, SetDefaultFontDuringSavingAsHtml.
"""
from pathlib import Path
import sys
from aspose.tasks import Project
from aspose.tasks.saving import HtmlSaveOptions
from aspose.tasks.visualization import PresentationFormat

# Allow this example to run independently of run_examples.py.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from system_fonts import CUSTOM_SYSTEM_FONT


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:SetDefaultFontDuringSavingAsHtml
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = HtmlSaveOptions()
    options.presentation_format = PresentationFormat.GANTT_CHART
    options.fit_content = True
    options.font_settings.use_project_default_font = False
    options.font_settings.default_font_name = CUSTOM_SYSTEM_FONT
    project.save(output_dir / "AddDefaultFontDuringSavingAsHtml_out.html", options)
    # ExEnd:SetDefaultFontDuringSavingAsHtml


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
