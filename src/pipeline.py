"""PipelineFlow orchestration - chains all agents into a single analysis pipeline."""

import json
import yaml
import os

from src.agents import pipeline_analyzer, optimizer, security_gate, debug_advisor


class PipelineFlowPipeline:
    """Orchestrates the full CI/CD pipeline analysis workflow.

    Execution order:
        1. pipeline_analyzer  - analyze raw pipeline config
        2. optimizer          - design optimized version
        3. security_gate      - security audit
        4. debug_advisor      - failure diagnosis tips
    """

    def __init__(self):
        self.results = {}

    def run(self, input_path):
        """Run the full pipeline analysis on a YAML file.

        Args:
            input_path: path to a pipeline YAML configuration file.

        Returns:
            dict containing results from all four agents, keyed by agent name.
        """
        with open(input_path, "r", encoding="utf-8") as f:
            raw = f.read()

        # Parse YAML to dict if needed
        try:
            pipeline_dict = yaml.safe_load(raw)
        except yaml.YAMLError:
            pipeline_dict = raw

        pipeline_yaml = yaml.dump(pipeline_dict) if isinstance(pipeline_dict, dict) else raw

        # Stage 1: Analyze
        print("[PipelineFlow] Stage 1/4 - Analyzing pipeline...")
        analysis = pipeline_analyzer.analyze({"pipeline": pipeline_yaml})
        self.results["analyzer"] = analysis

        # Stage 2: Optimize
        print("[PipelineFlow] Stage 2/4 - Optimizing pipeline...")
        optimization = optimizer.analyze({
            "pipeline": pipeline_yaml,
            "analysis": analysis,
        })
        self.results["optimizer"] = optimization

        # Stage 3: Security gate
        print("[PipelineFlow] Stage 3/4 - Running security audit...")
        security = security_gate.analyze({
            "pipeline": pipeline_yaml,
            "optimized_config": optimization.get("optimized_config", pipeline_yaml),
        })
        self.results["security_gate"] = security

        # Stage 4: Debug advisor
        print("[PipelineFlow] Stage 4/4 - Running failure diagnostics...")
        debug = debug_advisor.analyze({
            "pipeline": pipeline_yaml,
            "security": security,
        })
        self.results["debug_advisor"] = debug

        # Build summary
        self.results["summary"] = {
            "input": input_path,
            "stages_completed": 4,
            "security_score": security.get("score", "N/A"),
            "bottlenecks_found": len(analysis.get("bottlenecks", [])),
            "vulnerabilities_found": len(security.get("vulnerabilities", [])),
        }

        print("[PipelineFlow] All stages completed.")
        return self.results

    def save_report(self, output_path):
        """Save the accumulated results to a JSON file.

        Args:
            output_path: destination file path for the JSON report.
        """
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False)
        print(f"[PipelineFlow] Report saved to {output_path}")
