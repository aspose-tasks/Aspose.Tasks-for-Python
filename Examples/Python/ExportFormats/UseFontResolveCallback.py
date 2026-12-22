"""Replace fallback fonts using a font resolution callback.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, UseFontResolveCallback.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PresentationFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:UseFontResolveCallback
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = PdfSaveOptions()
    options.presentation_format = PresentationFormat.GANTT_CHART

    def resolve_font(args):
        if args.requested_font_name != args.resolved_font_name:
            args.resolved_font_name = "Arial"
        if args.requested_font_name == "Comic Sans MS":
            args.resolved_font_name = "Arial"

    options.font_settings.font_resolve_callback = resolve_font
    project.save(output_dir / "EstimatedMilestoneTasks_out3.pdf", options)
    # ExEnd:UseFontResolveCallback


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
