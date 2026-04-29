# 数据画像时序图

```mermaid
sequenceDiagram
    participant User as 用户
    participant View as 数据画像视图
    participant ProcessedData as 处理后数据
    participant DB as 数据库
    participant Chart as 图表生成器
    participant Template as 前端模板

    rect rgb(200, 220, 240)
        Note over User,Template: 出勤分析流程
        User->>View: 访问 /datavis/attendance/ (出勤分析页面)
        View->>View: 检查用户角色
        
        alt 学生用户
            View->>DB: 查询该学生的处理后数据
            DB-->>View: 返回学生数据
            View->>View: 按课程计算平均出勤率
        else 教师/管理员
            View->>DB: 查询所有学生的处理后数据
            DB-->>View: 返回所有数据
            View->>View: 按课程计算平均出勤率和学生数
        end
        
        View->>Chart: 准备图表数据
        Chart-->>View: 返回格式化的图表数据
        View->>Template: 渲染出勤分析页面
        Template-->>User: 显示出勤分析图表
    end

    rect rgb(220, 240, 200)
        Note over User,Template: 视频学习分析流程
        User->>View: 访问 /datavis/video/ (视频学习分析页面)
        View->>View: 检查用户角色
        
        alt 学生用户
            View->>DB: 查询该学生的处理后数据
            DB-->>View: 返回学生数据
            View->>View: 按课程计算视频完成率
        else 教师/管理员
            View->>DB: 查询所有学生的处理后数据
            DB-->>View: 返回所有数据
            View->>View: 按课程计算视频完成率和学生数
        end
        
        View->>Chart: 准备图表数据
        Chart-->>View: 返回格式化的图表数据
        View->>Template: 渲染视频学习分析页面
        Template-->>User: 显示视频学习分析图表
    end

    rect rgb(240, 200, 220)
        Note over User,Template: 作业分析流程
        User->>View: 访问 /datavis/assignment/ (作业分析页面)
        View->>View: 检查用户角色
        
        alt 学生用户
            View->>DB: 查询该学生的处理后数据
            DB-->>View: 返回学生数据
            View->>View: 按课程计算作业完成率和平均分
        else 教师/管理员
            View->>DB: 查询所有学生的处理后数据
            DB-->>View: 返回所有数据
            View->>View: 按课程计算作业完成率和平均分
        end
        
        View->>Chart: 准备图表数据
        Chart-->>View: 返回格式化的图表数据
        View->>Template: 渲染作业分析页面
        Template-->>User: 显示作业分析图表
    end

    rect rgb(200, 240, 220)
        Note over User,Template: 成绩分析流程
        User->>View: 访问 /datavis/score/ (成绩分析页面)
        View->>View: 检查用户角色
        
        alt 学生用户
            View->>DB: 查询该学生的处理后数据
            DB-->>View: 返回学生数据
            View->>View: 按课程计算平时成绩和期末成绩
        else 教师/管理员
            View->>DB: 查询所有学生的处理后数据
            DB-->>View: 返回所有数据
            View->>View: 按课程计算平时成绩和期末成绩
        end
        
        View->>Chart: 准备图表数据
        Chart-->>View: 返回格式化的图表数据
        View->>Template: 渲染成绩分析页面
        Template-->>User: 显示成绩分析图表
    end

    rect rgb(240, 220, 200)
        Note over User,Template: 综合分析流程
        User->>View: 访问 /datavis/comprehensive/ (综合分析页面)
        View->>View: 检查用户角色
        
        alt 学生用户
            View->>DB: 查询该学生的处理后数据
            DB-->>View: 返回学生数据
            View->>View: 按课程计算风险分数和预警情况
        else 教师/管理员
            View->>DB: 查询所有学生的处理后数据
            DB-->>View: 返回所有数据
            View->>View: 按课程计算风险分数和预警情况
        end
        
        View->>View: 计算安全课程数量
        View->>Chart: 准备图表数据
        Chart-->>View: 返回格式化的图表数据
        View->>Template: 渲染综合分析页面
        Template-->>User: 显示综合分析图表
    end
```

## 数据画像流程说明

### 1. 出勤分析

- **访问路径**：`/datavis/attendance/`
- **功能**：分析学生的出勤情况
- **数据处理**：
  - 学生：按课程计算个人平均出勤率
  - 教师/管理员：按课程计算平均出勤率和学生数
- **展示方式**：柱状图展示各课程的出勤率

### 2. 视频学习分析

- **访问路径**：`/datavis/video/`
- **功能**：分析学生的视频学习完成情况
- **数据处理**：
  - 学生：按课程计算个人视频完成率
  - 教师/管理员：按课程计算平均视频完成率和学生数
- **展示方式**：柱状图展示各课程的视频完成率

### 3. 作业分析

- **访问路径**：`/datavis/assignment/`
- **功能**：分析学生的作业完成情况
- **数据处理**：
  - 学生：按课程计算个人作业完成率和平均分
  - 教师/管理员：按课程计算平均作业完成率和平均分
- **展示方式**：柱状图和折线图展示各课程的作业完成率和平均分

### 4. 成绩分析

- **访问路径**：`/datavis/score/`
- **功能**：分析学生的成绩分布
- **数据处理**：
  - 学生：按课程计算个人平时成绩和期末成绩
  - 教师/管理员：按课程计算平均平时成绩和期末成绩
- **展示方式**：柱状图展示各课程的平时成绩和期末成绩

### 5. 综合分析

- **访问路径**：`/datavis/comprehensive/`
- **功能**：综合分析学生的学习风险情况
- **数据处理**：
  - 学生：按课程计算个人风险分数和预警情况
  - 教师/管理员：按课程计算平均风险分数和预警情况
  - 计算安全课程数量
- **展示方式**：饼图展示安全课程比例，柱状图展示各课程的风险分数

## 权限说明

- **所有用户**：需要登录才能访问数据画像页面
- **学生**：只能查看自己的数据
- **教师/管理员**：可以查看所有学生的数据

## 数据来源

- 所有数据都来自 `ProcessedData` 模型，该模型存储了处理后的学习行为数据
- 数据通过数据管理流程中的数据处理步骤生成