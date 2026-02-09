# MITSUI & CO. 商品预测挑战赛

## 基于时间序列特征的端到端排序模型（LambdaRank）

本仓库提供了一个用于 **MITSUI & CO. Commodity Prediction Challenge** 的完整端到端解决方案。

我们将原问题建模为一个 **按天进行的横截面排序（ranking）问题**，
并使用 **LightGBM 的 LambdaRank** 模型，结合时间序列滞后特征与市场指标进行建模。

---

## 核心思路

- 将问题从回归转化为 **每日商品排序问题**
- 利用 **历史标签的时间序列滞后特征** 捕捉短期动态
- 使用 **时间感知的交叉验证**，避免未来信息泄漏
- 通过 **多随机种子集成** 提升模型稳定性
- 提供多种 **诊断型可视化** 验证模型合理性

---

## 项目结构

```text
.
├── src/ # 核心特征工程与模型逻辑
│ ├── utils.py
│ ├── targets.py
│ ├── features.py
│ ├── metrics.py
│ └── init.py
│
├── notebooks/
│ └── MITSUI_CO_End_to_End.ipynb
│
├── outputs/
│ └── submission.csv
│
├── README.md
├── README_ZH.md
└── requirements.txt
```

---

## 📦 数据说明

所有数据均来自 Kaggle 官方比赛页面：

- `train.csv`：每日市场特征
- `train_labels.csv`：历史目标变量
- `test.csv`：测试集市场特征
- `target_pairs.csv`：需要预测的 `(date, target)` 组合
- `lagged_test_labels/`：官方提供的测试集历史滞后标签

**本项目未使用任何外部数据。**

---

## 🔧 特征工程

我们将数据构造成 **长表（long-format）** 形式，
其中每一行对应一个 `(date, target)` 组合。

主要特征包括：

- **目标标签滞后特征**（`lag_y_1`, `lag_y_2`, …）捕捉短期动量和时间依赖性，是最核心的信息来源。
- **目标身份特征**（`target_id`）允许模型学习不同商品之间的基础差异。
- **市场特征**
  包括成交量、持仓量以及相关股票的调整后指标。

训练集与测试集在特征构造逻辑上保持完全一致。

---

## 🤖 模型与训练策略

- **模型**：LightGBM LambdaRank
- **目标函数**：直接优化排序质量（NDCG）
- **标签处理**：
  将每日连续目标值离散化为多个相关性等级，用于排序训练。
- **验证方式**：
  基于时间顺序的交叉验证，并设置时间间隔以避免信息泄漏。
- **稳定性策略**：
  使用多个随机种子训练模型并进行集成平均。

---

## 验证与诊断

为验证模型的正确性与稳定性，Notebook 中包含以下分析：

- **按天 Spearman 相关系数的 Sharpe 比率**用于评估排序效果在时间维度上的稳定性。
- **预测值与真实值散点图**检查预测是否保持合理的单调关系。
- **基于 gain 的特征重要性分析**
  帮助理解模型主要依赖的信号来源。

> 在时间序列排序任务中，最近一期的滞后标签通常具有最强的信息量。
> 因此，`lag_y_1` 等特征的重要性占比显著是符合预期的现象，
> 并不代表数据泄漏。

---

## 如何运行

### 方式一：在 Kaggle 上运行（推荐）

1. 打开对应的 Kaggle Notebook。
2. 添加官方比赛数据作为 Input。
3. 额外添加包含 `src/` 代码的自定义 Dataset。
4. 点击 **Run All** 即可。

最终的提交文件将生成在：

```bash
outputs/submission.csv
```

---

### 方式二：本地运行

```bash
pip install -r requirements.txt
```

将 Kaggle 数据放置在：

```bash
data/mitsui-commodity-prediction-challenge/
```

然后运行 Notebook：

```bash
notebooks/MITSUI_CO_End_to_End.ipynb
```

### 可复现性说明

- 所有随机过程均设置固定种子。
- 严格遵守时间顺序，不使用未来信息。
- 从空环境开始即可完整复现结果。
