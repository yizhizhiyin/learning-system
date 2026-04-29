# 学生局部实体联系图

```mermaid
erDiagram
    CustomUser ||--o{ RawData : "拥有"
    CustomUser ||--o{ ProcessedData : "拥有"
    CustomUser ||--o{ WarningRecord : "相关"

    CustomUser {
        int id PK "主键"
        string username UK "用户名"
        string password "密码"
        string email "邮箱"
        string role "角色"
        string student_id UK "学号"
        string gender "性别"
        int age "年龄"
        string grade "年级"
        string major "专业"
        string department "院系"
        float gpa "平均学分绩点"
        float attendance_rate "出勤率"
        int study_time "每日学习时长"
        float assignment_completion_rate "作业完成率"
        bool is_at_risk "是否预警"
        int risk_level "预警等级"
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

## 学生视角说明

### 主要实体

1. **CustomUser（用户）**：学生自己的基本信息
2. **Course（课程）**：学生所选的课程
3. **RawData（原始数据）**：学生的学习行为原始记录
4. **ProcessedData（处理后数据）**：学生的学习行为统计数据
5. **WarningRecord（预警记录）**：与学生相关的学业预警记录

### 核心业务关系

- 学生拥有多条原始数据记录
- 学生拥有多条处理后数据记录
- 学生可能有多条预警记录
- 课程包含学生的学习数据

### 学生权限

| 功能 | 权限 |
|------|------|
| 个人信息管理 | 查看、修改 |
| 学习数据查看 | 查看自己的数据 |
| 预警信息查看 | 查看自己的预警 |
| 数据管理 | 无 |
| 系统管理 | 无 |