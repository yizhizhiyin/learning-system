# 学业预警时序图

```mermaid
sequenceDiagram
    participant Teacher as 教师/管理员
    participant View as 预警视图
    participant Analysis as 决策树分析
    participant DB as 数据库
    participant ProcessedData as 处理后数据
    participant WarningRecord as 预警记录

    rect rgb(200, 220, 240)
        Note over Teacher,DB: 预警分析流程
        Teacher->>View: 访问预警统计页面
        View-->>Teacher: 显示预警统计页面
        
        Teacher->>View: 点击"执行预警分析"按钮
        View->>DB: 清空现有预警记录
        DB-->>View: 清空成功
        
        View->>DB: 获取所有处理后的数据
        DB-->>View: 返回处理后数据
        
        alt 没有处理后数据
            View-->>Teacher: 显示错误信息
        else 有处理后数据
            View->>Analysis: 准备训练数据
            Analysis->>Analysis: 训练决策树模型
            
            loop 遍历每条数据
                Analysis->>Analysis: 预测预警等级
                Analysis->>Analysis: 生成预警内容
                View->>DB: 创建预警记录
                DB-->>View: 保存成功
            end
            
            View-->>Teacher: 显示分析完成信息
        end
    end

    rect rgb(220, 240, 200)
        Note over Teacher,DB: 预警统计流程
        Teacher->>View: 访问预警统计页面
        View->>DB: 检查是否存在预警记录
        
        alt 没有预警记录
            View-->>Teacher: 显示空数据页面
        else 有预警记录
            View->>DB: 获取总体预警统计
            DB-->>View: 返回统计数据
            
            View->>DB: 按课程统计预警
            DB-->>View: 返回课程统计数据
            
            View->>DB: 按院系统计预警
            DB-->>View: 返回院系统计数据
            
            View->>DB: 计算特征重要性
            DB-->>View: 返回特征数据
            
            View-->>Teacher: 显示预警统计页面
        end
    end

    rect rgb(240, 200, 220)
        Note over Teacher,DB: 预警处理流程
        Teacher->>View: 访问预警记录列表
        View->>DB: 查询预警记录
        DB-->>View: 返回预警记录
        View-->>Teacher: 显示预警记录列表
        
        Teacher->>View: 查看预警详情
        View->>DB: 查询预警详情
        DB-->>View: 返回预警详情
        View-->>Teacher: 显示预警详情
        
        Teacher->>View: 更新预警状态
        View->>DB: 保存预警状态和处理意见
        DB-->>View: 保存成功
        View-->>Teacher: 显示更新成功信息
    end
```

## 学业预警流程说明

### 1. 预警分析流程

- **触发条件**：教师或管理员点击"执行预警分析"按钮
- **处理步骤**：
  1. 清空现有预警记录
  2. 获取所有处理后的数据
  3. 准备训练数据
  4. 训练决策树模型
  5. 对每条数据进行预测，生成预警记录
  6. 保存预警记录到数据库

- **预警等级划分**：
  - 风险分数 < 30：低风险（1级）
  - 30 ≤ 风险分数 < 50：中风险（2级）
  - 风险分数 ≥ 50：高风险（3级）

- **预警内容生成**：
  - 出勤率 < 80%："出勤率较低"
  - 视频完成率 < 70%："视频学习完成率不足"
  - 作业完成率 < 80%："作业完成率较低"
  - 平时成绩 < 60分："平时成绩不及格"

### 2. 预警统计流程

- **访问路径**：`/learn_warning/statistics/`
- **统计内容**：
  - 总体预警统计：总预警数、低风险数、中风险数、高风险数
  - 按课程统计：各课程的预警分布
  - 按院系统计：各院系的预警分布
  - 特征重要性：各指标对预警的影响程度

### 3. 预警处理流程

- **处理操作**：
  - 查看预警详情
  - 更新预警状态（待处理、处理中、已解决、已忽略）
  - 添加处理意见
  - 记录处理人及处理时间

## 数据来源

- **处理后数据**：来自 `ProcessedData` 模型，包含学生的学习行为数据
- **预警记录**：存储在 `WarningRecord` 模型中，包含预警详情、风险等级、处理状态等信息

## 技术实现

- **决策树算法**：使用 `sklearn.tree.DecisionTreeClassifier` 进行预警分析
- **特征值**：
  - 出勤率
  - 视频完成率
  - 作业完成率
  - 平时成绩（归一化处理）
- **预警内容生成**：根据各指标的阈值生成针对性的预警内容