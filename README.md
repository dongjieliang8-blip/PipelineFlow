# PipelineFlow — CI/CD 流水线编排 Agent

基于多 Agent 长链推理的 CI/CD 流水线编排系统。

## 安装

```bash
pip install -r requirements.txt
```

## 配置

在项目根目录创建 `.env` 文件：

```
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_BASE_URL=https://token-plan-cn.xiaomimimo.com/v1
DEEPSEEK_MODEL=mimo-v2.5
```

## 使用

```bash
# 运行流水线优化
python -m src.main optimize --input ./demo/sample_data/sample_pipeline.yaml

# 查看报告
python -m src.main report --input ./output/pipelineflow_report.json
```

## 项目结构

```
pipelineflow/
├── src/
│   ├── main.py
│   ├── pipeline.py
│   ├── utils.py
│   └── agents/
│       ├── pipeline_analyzer.py
│       ├── optimizer.py
│       ├── security_gate.py
│       └── debug_advisor.py
├── demo/sample_data/
├── tests/
├── requirements.txt
└── APPLICATION.md
```
