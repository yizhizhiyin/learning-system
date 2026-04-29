# 教师局部实体联系图

```mermaid
erDiagram
    CustomUser ||--o{ RawData : "管理"
    CustomUser ||--o{ ProcessedData : "查看"
    CustomUser ||--o{ WarningRecord : "处理"
    CustomUser ||--o{ Course : "管理"

    CustomUser {
        int id PK "主键"
        string username UK "用户名"
        string password "密码"
        string email "邮箱"
        string role "角色"
        string teacher_id UK "工号"
        string department "院系"
        string title "职称"
        string research_field "研究方向"
        bool is_active "是否激活"
        bool is_staff "是否员工"
        bool is_superuser "是否超级用户"
    }

    Course ||--o{ RawData : "包含"
    Course ||--o{ ProcessedData : "包含"
    Course ||--o{ WarningRecord : "涉及"

    Course {
        int id PK "主键"
        string name "课程名称"
        string course_code UK "课程代码"
        float credit "学分"
        string semester "学期"
    }

    RawData {
        int id PK "主键"
        int student_id FK "学生"
        int course_id FK "课程"
        date date "日期"
        bool is_attended "是否出勤"
        int video_watched_duration "视频观看时长"
        int video_total_duration "视频总时长"
        float assignment_score "作业得分"
        float regular_score "平时成绩"
        float final_score "期末成绩"
    }

    ProcessedData {
        int id PK "主键"
        int student_id FK "学生"
        int course_id FK "课程"
        date start_date "开始日期"
        date end_date "结束日期"
        float attendance_rate "出勤率"
        float video_completion_rate "视频完成度"
        float assignment_completion_rate "作业完成度"
        float regular_score "平时成绩"
        float final_score "期末成绩"
        float risk_score "风险得分"
        int warning_level "预警等级"
    }

    WarningRecord {
        int id PK "主键"
        int student_id FK "学生"
        int course_id FK "课程"
        int processed_data_id FK "关联数据"
        date warning_date "预警日期"
        text warning_content "预警内容"
        int risk_level "风险等级"
        string status "处理状态"
        int handler_id FK "处理人"
        datetime handling_time "处理时间"
    }
```

## 教师视角说明

### 主要实体

1. **CustomUser（用户）**：教师可以查看用户信息，但通常不直接管理用户
2. **Course（课程）**：教师可以管理所教授的课程信息
3. **RawData（原始数据）**：教师可以添加、编辑和管理学生的学习行为原始数据
4. **ProcessedData（处理后数据）**：教师可以查看处理后的统计数据
5. **WarningRecord（预警记录）**：教师可以执行预警分析和处理预警

### 核心业务关系

- 教师管理多个课程，课程包含多条原始数据
- 原始数据经过处理生成处理后数据
- 处理后数据生成预警记录
- 教师处理预警记录

### 教师权限

| 功能 | 权限 |
|------|------|
| 课程管理 | 增删改查（部分） |
| 原始数据管理 | 增删改查 |
| 数据查看 | 查看所有学生数据 |
| 数据处理 | 执行 |
| 预警管理 | 分析、处理 |