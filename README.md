# synthdata

合成数据实验仓库：数据合成方法、数据评估方法，以及自研合成数据框架。

## 目录结构

```
synthdata/
├── README.md
├── pyproject.toml
├── .gitignore
│
├── methods/                   # 各种方法的独立实现
│   ├── synthesis/             # 数据合成方法
│   └── evaluation/            # 数据评估方法
│
├── framework/                 # 自研合成数据框架
│   ├── agent/                 # Agent 主循环
│   ├── pipeline/              # 流程编排
│   ├── config/                # 配置管理
│   └── schemas/               # 数据与评估结果的结构定义
│
├── experiments/               # 实验与实验脚本
│   ├── synthesis/             # 数据合成实验
│   │   ├── configs/           # 实验配置
│   │   ├── run.py             # 实验入口
│   │   └── data/
│   │       ├── sourceData/    # 实验使用的源数据
│   │       └── outputData/    # 实验产生的数据
│   └── evaluation/            # 数据评估实验
│       ├── configs/           # 实验配置
│       ├── run.py             # 实验入口
│       └── data/
│           ├── sourceData/    # 实验使用的源数据
│           └── outputData/    # 实验产生的数据
│
├── tests/                     # 开发过程中的模块化测试脚本
│   ├── methods/
│   └── framework/
│
└── data/                      # 后续开发可能会用到的真实数据
```

## 各目录放什么、怎么用

| 目录 | 放什么 | 怎么用 |
| --- | --- | --- |
| `methods/synthesis/` | 各种数据合成方法的独立实现，一种方法一个模块 | 被 `experiments/synthesis/` 调用；也可单独 import 复用 |
| `methods/evaluation/` | 各种数据评估方法的独立实现 | 被 `experiments/evaluation/` 调用；也可单独 import 复用 |
| `framework/agent/` | Agent 主循环（调用模型、工具、循环控制） | 框架核心，供 pipeline 与实验调用 |
| `framework/pipeline/` | 流程编排（把 agent、方法、评估串成完整流程） | 组装并运行合成/评估流程 |
| `framework/config/` | 配置管理（加载配置、默认值、参数覆盖） | 统一读取 `experiments/*/configs/` 里的配置 |
| `framework/schemas/` | 数据与评估结果的结构定义（如 dataclass/pydantic 模型） | 各模块统一使用这些 schema 交换数据 |
| `experiments/synthesis/configs/` | 合成实验的配置文件（yaml/json 等） | 运行时通过 `--config` 传入 `run.py` |
| `experiments/synthesis/run.py` | 合成实验入口 | `python experiments/synthesis/run.py --config <config> --source-data <dir> --output-dir <dir>` |
| `experiments/synthesis/data/sourceData/` | 该实验使用的原始输入数据 | 由 `run.py` 读取 |
| `experiments/synthesis/data/outputData/` | 合成实验产出的数据 | 由 `run.py` 写入（默认被 `.gitignore` 忽略） |
| `experiments/evaluation/configs/` | 评估实验的配置文件 | 运行时通过 `--config` 传入 `run.py` |
| `experiments/evaluation/run.py` | 评估实验入口 | `python experiments/evaluation/run.py --config <config> --source-data <dir> --output-dir <dir>` |
| `experiments/evaluation/data/sourceData/` | 评估实验使用的待评估数据 | 由 `run.py` 读取 |
| `experiments/evaluation/data/outputData/` | 评估实验产出的结果 | 由 `run.py` 写入（默认被 `.gitignore` 忽略） |
| `tests/methods/` | methods 下各方法的模块化测试脚本 | `python tests/methods/<test>.py` 或 `pytest tests/methods` |
| `tests/framework/` | framework 各模块的模块化测试脚本 | `python tests/framework/<test>.py` 或 `pytest tests/framework` |
| `data/` | 后续开发可能复用的真实数据集 | 按需读取，建议单独管理大文件 |

## 快速开始

```bash
# 以可编辑模式安装（methods、framework 可被直接 import）
pip install -e .

# 查看实验入口参数
python experiments/synthesis/run.py --help
python experiments/evaluation/run.py --help
```
