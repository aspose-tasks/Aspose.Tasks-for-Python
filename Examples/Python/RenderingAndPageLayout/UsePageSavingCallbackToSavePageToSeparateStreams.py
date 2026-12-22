"""Render pages to separate memory streams.

Source: Examples/CSharp/ExIPageSavingCallback.cs, UsePageSavingCallbackToSavePageToSeparateStreams.
"""
from pathlib import Path
from io import BytesIO
from aspose.tasks import Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat


class CustomPageSavingCallback:
    def __init__(self):
        self.page_streams = []

    def page_saving(self, args):
        stream = BytesIO()
        args.stream = stream
        # Keep BytesIO open until the caller has processed the page.
        args.keep_stream_open = True
        self.page_streams.append(stream)

    def on_finish(self):
        pass


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Homemoveplan.mpp")
    options = ImageSaveOptions(SaveFileFormat.PNG)
    callback = CustomPageSavingCallback()
    options.page_saving_callback = callback
    options.render_to_single_page = False
    try:
        with BytesIO() as sink:
            project.save(sink, options)
        for stream in callback.page_streams:
            # Process each page stream.
            print(f"Page bytes: {len(stream.getvalue())}")
    finally:
        for stream in callback.page_streams:
            stream.close()
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
