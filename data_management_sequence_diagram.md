# 数据管理时序图

```mermaid
sequenceDiagram
    participant Teacher as 教师/管理员
    participant Admin as Django Admin界面
    participant RawData as 原始数据(RawData)
    participant ProcessedData as 处理后数据(ProcessedData)
    participant DB as 数据库
    participant Calculator as 风险计算器

    rect rgb(200, 220, 240)
        Note over Teacher,DB: 原始数据管理流程
        Teacher->>Admin: 访问原始数据管理页面
        Admin-->>Teacher: 显示原始数据列表
        
        Teacher->>Admin: 添加/编辑原始数据
        Admin->>DB: 保存原始数据记录
        DB-->>Admin: 保存成功
        Admin-->>Teacher: 显示保存结果
        
        alt 批量导入数据
            Teacher->>Admin: 上传数据文件
            Admin->>Admin: 解析数据文件
            loop 遍历每条数据
                Admin->>DB: 批量保存原始数据
            end
            DB-->>Admin: 批量保存成功
            Admin-->>Teacher: 显示导入结果
        end
    end

    rect rgb(220, 240, 200)
        Note over Teacher,Calculator: 数据处理流程
        Teacher->>Admin: 访问数据处理页面
        Admin-->>Teacher: 显示处理选项页面
        
        Teacher->>Admin: 点击"处理数据"按钮
        Admin->>DB: 清除旧的处理数据
        DB-->>Admin: 清除成功
        
        Admin->>DB: 获取所有原始数据
        DB-->>Admin: 返回原始数据列表
        
        loop 遍历每个学生
            loop 遍历每个课程
                Admin->>Admin: 按学生和课程分组处理
                
                Admin->>Admin: 计算出勤率
                Note over Admin: 出勤率 = 出勤次数/总记录数
                
                Admin->>Admin: 计算视频完成率
                Note over Admin: 视频完成率 = 视频观看时长/视频总时长
                
                Admin->>Admin: 计算作业完成率
                Note over Admin: 作业完成率 = 有成绩的作业数/总作业数
                
                Admin->>Admin: 计算平均成绩
                Note over Admin: 平均成绩 = 成绩总和/记录数
                
                Admin->>Calculator: 计算风险分数
                Calculator->>Calculator: 应用权重计算
                Note over Calculator: 权重: 出勤30%, 视频20%, 作业25%, 成绩25%
                Note over Calculator: 风险分数 = Σ(1-指标值)×权重×100
                
                Calculator->>Calculator: 确定预警等级
                Note over Calculator: <30:无风险, 30-50:低风险, 50-70:中风险, >70:高风险
                
                Calculator-->>Admin: 返回风险分数和预警等级
                
                Admin->>DB: 保存处理后的数据
                DB-->>Admin: 保存成功
            end
        end
        
        Admin-->>Teacher: 显示处理结果
    end

    rect rgb(240, 200, 220)
        Note over Teacher,DB: 课程管理流程
        Teacher->>Admin: 访问课程管理页面
        Admin-->>Teacher: 显示课程列表
        
        Teacher->>Admin: 添加/编辑/删除课程
        Admin->>DB: 执行相应操作
        DB-->>Admin: 操作成功
        Admin-->>Teacher: 显示操作结果
    end
```

## 数据管理流程说明

### 1. 原始数据管理流程

- **数据录入**：教师或管理员通过 Django Admin 界面添加或编辑原始数据
- **数据字段**：
  - 出勤数据：是否出勤、签到时间
  - 视频学习：观看时长、总时长
  - 作业数据：作业得分、作业总分、提交时间
  - 成绩数据：平时成绩、期末成绩
- **批量导入**：支持通过上传数据文件批量导入原始数据

### 2. 数据处理流程

- **触发条件**：教师或管理员点击"处理数据"按钮
- **处理步骤**：
  1. 清除旧的处理数据
  2. 按学生和课程分组获取原始数据
  3. 对每组数据进行统计分析
  4. 计算风险分数和预警等级
  5. 保存处理结果

- **计算公式**：
  - 出勤率 = 出勤次数 / 总记录数
  - 视频完成率 = 视频观看时长 / 视频总时长
  - 作业完成率 = 有成绩的作业数 / 总作业数
  - 风险分数 = (1-出勤率)×0.3 + (1-视频完成率)×0.2 + (1-作业完成率)×0.25 + (1-成绩/100)×0.25) × 100

- **预警等级**：
  - 0-30分：无风险
  - 30-50分：低风险
  - 50-70分：中风险
  - 70分以上：高风险

### 3. 课程管理流程

- **管理操作**：添加、编辑、删除课程信息
- **课程信息**：课程代码、课程名称、学分、学期

## 权限说明

| 功能 | 管理员 | 教师 | 学生 |
|------|--------|------|------|
| 课程管理 | ✓ | ✓ | - |
| 原始数据管理 | ✓ | ✓ | - |
| 数据处理 | ✓ | ✓ | - |
| 查看数据 | ✓ | ✓ | ✓（仅自己的数据）|