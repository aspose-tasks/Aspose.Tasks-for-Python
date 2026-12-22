"""Export HTML resources using saving callbacks.

Source: Examples/CSharp/ExICssSavingCallback.cs, ResourcePrefixForNestedResourcesExample.
"""
from pathlib import Path
from aspose.tasks import FontFaceType, Project, ResourceExportType
from aspose.tasks.saving import HtmlSaveOptions
from aspose.tasks.visualization import PageSize, Timescale


class ResourcePrefixForNestedResources:
    def __init__(self, output_dir):
        self.output_dir = output_dir

    def _save_resource(self, args, folder, uri_folder=None):
        directory = self.output_dir / folder
        directory.mkdir(parents=True, exist_ok=True)
        args.stream = (directory / args.file_name).open("wb")
        args.keep_stream_open = False
        args.uri = (self.output_dir / (uri_folder or folder) / args.file_name).as_posix()

    def css_saving(self, args):
        self._save_resource(args, "css")

    def font_saving(self, args):
        self._save_resource(args, "fonts")

    def image_saving(self, args):
        if args.file_name.endswith("png"):
            self._save_resource(args, "resources/nestedResources", "resources")
        else:
            self._save_resource(args, "resources")

    def get_save_options(self, page_number):
        options = HtmlSaveOptions()
        options.include_project_name_in_page_header = False
        options.include_project_name_in_title = False
        options.page_size = PageSize.A3
        options.timescale = Timescale.THIRDS_OF_MONTHS
        options.reduce_footer_gap = True
        options.font_face_types = FontFaceType.TTF
        options.export_css = ResourceExportType.AS_FILE
        options.export_fonts = ResourceExportType.AS_FILE
        options.export_images = ResourceExportType.AS_FILE
        options.font_saving_callback = self
        options.css_saving_callback = self
        options.image_saving_callback = self
        options.pages = [page_number]
        return options


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    callback = ResourcePrefixForNestedResources(output_dir)
    options = callback.get_save_options(1)
    project.save(output_dir / "document_out.html", options)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
