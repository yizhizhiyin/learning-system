# 决策树应用流程图

```mermaid
flowchart TD
    A[开始执行预警分析] --> B[清空现有预警记录]

    B --> C[获取所有 ProcessedData]

    C --> D{是否有处理后数据?}

    D -->|否| E[返回错误信息]
    D -->|是| F[遍历每条数据]

    F --> G[提取特征数据]
    G --> H[出勤率]
    G --> I[视频完成率]
    G --> J[作业完成率]
    G --> K[平时成绩/100]

    H --> L[构建特征矩阵 X]
    I --> L
    J --> L
    K --> L

    L --> M[根据 risk_score 确定预警等级]
    M --> N[构建标签向量 y]

    N --> O[训练决策树模型<br/>DecisionTreeClassifier<br/>max_depth=4, random_state=42]

    O --> P[遍历每条数据执行预测]

    P --> Q[提取特征<br/>reshape 1x4]

    Q --> R[执行预测<br/>clf.predict features]

    R --> S[生成预警内容<br/>根据阈值规则]

    S --> T[创建 WarningRecord]

    T --> U{还有更多数据?}

    U -->|是| P
    U -->|否| V[返回成功信息]

    V --> W[预警分析完成]
```

## 决策树应用流程说明

### 阶段一：数据准备

1. **获取数据**：从 `ProcessedData` 模型获取所有处理后的学习数据
2. **特征提取**：提取4个特征值构建特征矩阵 X
   - 出勤率 (attendance_rate)
   - 视频完成率 (video_completion_rate)
   - 作业完成率 (assignment_completion_rate)
   - 平时成绩归一化 (regular_score / 100)
3. **标签构建**：根据风险分数确定预警等级标签 y
   - risk_score < 30 → 低风险(1)
   - risk_score < 50 → 中风险(2)
   - risk_score >= 50 → 高风险(3)

### 阶段二：模型训练

4. **创建分类器**：`DecisionTreeClassifier(max_depth=4, random_state=42)`
5. **训练模型**：`clf.fit(X, y)`

### 阶段三：预测应用

6. **遍历数据**：对每条 ProcessedData 执行预测
7. **特征提取**：同样提取4个特征
8. **预测预警等级**：`clf.predict(features)`
9. **生成预警内容**：根据阈值规则生成具体预警信息
10. **保存记录**：创建 WarningRecord 并保存到数据库

### 预警内容生成规则

| 指标 | 阈值 | 预警内容 |
|------|------|----------|
| 出勤率 | < 80% | 出勤率较低 |
| 视频完成率 | < 70% | 视频学习完成率不足 |
| 作业完成率 | < 80% | 作业完成率较低 |
| 平时成绩 | < 60分 | 平时成绩不及格 |