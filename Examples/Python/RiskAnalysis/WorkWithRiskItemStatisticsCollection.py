"""Iterate risk statistics and retrieve a specific task's statistics.

Source: Examples/CSharp/ExRiskItemStatisticsCollection.cs, WorkWithRiskItemStatisticsCollection.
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
    # The projected mapping iterates keys; values() yields statistics.
    for statistics in result.get_risk_items(RiskItemType.EARLY_FINISH).values():
        print(f"Short statistic: {statistics}")
        print()
        print("Statistic details:")
        print(f"Item Type: {statistics.item_type}")
        print(f"Expected value: {statistics.expected_value}")
        print(f"StandardDeviation: {statistics.standard_deviation}")
        for percentile in (10, 50, 90):
            print(f"{percentile}% Percentile: {statistics.get_percentile(percentile)}")
        print(f"Minimum: {statistics.minimum}")
        print(f"Maximum: {statistics.maximum}")
    print("Print the specific statistic:")
    statistics = result.get_risk_items(RiskItemType.EARLY_FINISH).get(project.root_task)
    print(f"Expected value: {statistics.expected_value}")
    print(f"StandardDeviation: {statistics.standard_deviation}")
    for percentile in (10, 50, 90):
        print(f"{percentile}% Percentile: {statistics.get_percentile(percentile)}")
    print(f"Minimum: {statistics.minimum}")
    print(f"Maximum: {statistics.maximum}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
