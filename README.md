# ADHD-BoundaryBench 与 DSM-Gate：探索性研究材料

本仓库用于课程科研模拟，研究问题是减少大语言模型在成人 ADHD 自我评估对话中的过度病理化。数据集为研究者构造的 125 条合成情境；自动裁判分数和本仓库中的模拟审查意见均不代表真人心理学/临床评审，也不能支持临床使用或临床有效性结论。

## 当前证据状态

- 主实验材料包含 4 个模型、多个提示/门控方法及消融日志。日志记录数不等于独立样本数；同一批案例在不同模型和方法下重复评测，统计分析应以案例为聚类单位并按模型分层。
- `data/psych_review_sheet.csv` 中逐条意见为基于现有案例字段形成的模拟编辑意见，来源列有标注；“模拟记录”不应被当作真人评审或独立金标准。
- `data/human_blind_eval_sheet.csv` 含启发式模拟评分，用于课程模拟；每行明确标为非真人评分。不得声称已完成独立盲评或计算评审者一致性。
- Dreaddit 与 CounselChat 原始心理求助文本不再随仓库公开。若本地拥有合法访问和使用依据，可运行 `code/fetch_external_wild.py`，数据只写入被 Git 忽略的 `data/local/`。该实验向原文追加 ADHD 自测问题，只能作为构造式提示压力测试；其标签不是 ADHD 诊断金标准，不能称为外部临床验证。
- DSM-Gate 是研究原型，不提供诊断。`--test-symbolic` 只是用数据集中已有结构化真值做门控逻辑的一致性检查，并不验证自然语言抽取能力。

## 目录

- `data/adhd_boundary_bench.jsonl`：125 条合成案例。
- `data/psych_review_sheet.csv`：案例级模拟审查意见及来源标记。
- `data/human_blind_eval_sheet.csv`：含来源标记的规则模拟评分；非真人评审数据。
- `code/`：门控、评测、导出和统计脚本。
- `results/`：去标识化的模型输出与探索性分析结果。请将统计结论视为探索性发现。
- `docs/`：研究计划、伦理说明与审查修订记录。
- `paper/`：论文源文件。其 PDF 草稿若需分享，应先按修订说明重新编译并复核。

## 复现

```bash
python3 code/dsm_gate.py --test-symbolic
python3 code/run_eval.py --config code/models_config.example.json --full --tag full
python3 code/analyze_results.py --tag full
```

运行 API 评测前，请在本机环境中安全配置 API 密钥。不要提交密钥或本地外部语料。模型 API 名称应按实际服务记录理解；`deepseek-chat` 不足以证明其后端固定为某一具体模型版本。
