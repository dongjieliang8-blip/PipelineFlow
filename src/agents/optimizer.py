"""Optimizer Agent - Designs optimized CI/CD pipeline configurations."""

import json
from ..utils import call_llm

SYSTEM_PROMPT = (
    "You are a CI/CD pipeline optimization specialist. Given analysis results of a "
    "pipeline, propose an optimized configuration that improves execution time, "
    "reduces resource consumption, and maintains reliability."
)


def analyze(data):
    """Analyze pipeline data and produce an optimized pipeline design.

    Args:
        data: dict with keys:
            - pipeline: original pipeline YAML content
            - analysis: output from pipeline_analyzer (stages, bottlenecks, etc.)

    Returns:
        dict with keys: optimized_config, estimated_improvements, changes, rationale
    """
    pipeline_content = data.get("pipeline", "")
    if isinstance(pipeline_content, dict):
        import yaml
        pipeline_content = yaml.dump(pipeline_content)

    analysis = data.get("analysis", {})
    analysis_text = json.dumps(analysis, indent=2, ensure_ascii=False)

    prompt = (
        "Given the following CI/CD pipeline and its analysis, design an optimized version.\n\n"
        "Original pipeline:\n"
        "```yaml\n"
        f"{pipeline_content}\n"
        "```\n\n"
        "Analysis:\n"
        f"{analysis_text}\n\n"
        "Return a JSON object with exactly these keys:\n"
        "- optimized_config: the optimized pipeline in YAML-like string format\n"
        "- estimated_improvements: dict with keys like time_saved_pct, resource_savings_pct\n"
        "- changes: list of {description, reason} objects describing each change\n"
        "- rationale: overall optimization rationale\n\n"
        "Return ONLY the JSON object, no extra text."
    )

    raw = call_llm(prompt, system_prompt=SYSTEM_PROMPT)
    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        result = {
            "optimized_config": "",
            "estimated_improvements": {},
            "changes": [],
            "rationale": raw,
        }

    return result
