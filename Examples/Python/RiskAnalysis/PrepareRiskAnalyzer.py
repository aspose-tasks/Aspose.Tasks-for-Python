"""Analyze project risks and replace the analyzer settings.

Source: Examples/CSharp/ExRiskAnalyzer.cs, PrepareRiskAnalyzer.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.riskanalysis import (
    ConfidenceLevel,
    ProbabilityDistributionType,
    RiskAnalysisSettings,
    RiskAnalyzer,
    RiskItemType,
    RiskPattern,
)


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    settings = RiskAnalysisSettings()
    settings.iterations_count = 200
    project = Project(data_dir / "Software Development Plan-1.mpp")
    task = project.root_task.children.get_by_id(17)

    # Set the distribution and optimistic/pessimistic duration percentages.
    pattern = RiskPattern(task)
    pattern.distribution = ProbabilityDistributionType.NORMAL
    pattern.optimistic = 70
    pattern.pessimistic = 130
    pattern.confidence_level = ConfidenceLevel.CL75
    settings.patterns.append(pattern)

    analyzer = RiskAnalyzer(settings)
    result = analyzer.analyze(project)
    statistics = result.get_risk_items(RiskItemType.EARLY_FINISH).get(project.root_task)
    print(f"Expected value: {statistics.expected_value}")
    print(f"StandardDeviation: {statistics.standard_deviation}")
    for percentile in (10, 50, 90):
        print(f"{percentile}% Percentile: {statistics.get_percentile(percentile)}")
    print(f"Minimum: {statistics.minimum}")
    print(f"Maximum: {statistics.maximum}")

    settings = RiskAnalysisSettings()
    settings.iterations_count = 300
    analyzer.settings = settings
    result = analyzer.analyze(project)
    statistics = result.get_risk_items(RiskItemType.EARLY_FINISH).get(project.root_task)
    print(f"Expected value: {statistics.expected_value}")
    print(f"StandardDeviation: {statistics.standard_deviation}")
    for percentile in (10, 50, 90):
        print(f"{percentile}% Percentile: {statistics.get_percentile(percentile)}")
    print(f"Minimum: {statistics.minimum}")
    print(f"Maximum: {statistics.maximum}")
    result.save_report(output_dir / "AnalysisReport_out.pdf")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
