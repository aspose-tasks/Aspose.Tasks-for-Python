"""Replace fallback fonts using a font resolution callback.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, UseFontResolveCallback.
"""
from pathlib import Path
import sys
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PresentationFormat

# Allow this example to run independently of run_examples.py.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from system_fonts import DEFAULT_SYSTEM_FONT, CUSTOM_SYSTEM_FONT


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:UseFontResolveCallback
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = PdfSaveOptions()
    options.presentation_format = PresentationFormat.GANTT_CHART

    def resolve_font(args):
        if args.requested_font_name == DEFAULT_SYSTEM_FONT:
            args.resolved_font_name = CUSTOM_SYSTEM_FONT
        elif args.requested_font_name != args.resolved_font_name:
            args.resolved_font_name = DEFAULT_SYSTEM_FONT

    options.font_settings.font_resolve_callback = resolve_font
    project.save(output_dir / "EstimatedMilestoneTasks_out3.pdf", options)
    # ExEnd:UseFontResolveCallback


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
