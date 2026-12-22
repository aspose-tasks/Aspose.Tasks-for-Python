"""Report progress while loading a project.

Source: Examples/CSharp/ExLoadOptions.cs, WorkWithProjectLoadingCallback.
"""
from pathlib import Path
from aspose.tasks import LoadOptions, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithProjectLoadingCallback
    class ProgressNotificationCallback:
        def notify(self, args):
            print(f"Step: {args.current_step_name}, Step Progress: {args.current_step_progress}%, Total Progress: {args.estimated_total_progress}%")

    options = LoadOptions()
    options.project_loading_callback = ProgressNotificationCallback()
    project = Project(data_dir / "Project.mpp", options)
    print("Project loaded successfully.")
    # ExEnd:WorkWithProjectLoadingCallback


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
