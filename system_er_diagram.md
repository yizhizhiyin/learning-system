# 系统总体ER图

```mermaid
erDiagram
    CustomUser ||--o{ RawData : "拥有"
    CustomUser ||--o{ ProcessedData : "拥有"
    CustomUser ||--o{ WarningRecord : "产生"
    CustomUser {
        int id PK
        string username UK
        string password
        string email UK
        string student_id UK "学号"
        string teacher_id UK "工号"
        string role "角色"
        string gender "性别"
        int age "年龄"
        string grade "年级"
        string major "专业"
        string department "院系"
        string title "职称"
        string research_field "研究方向"
        float gpa "平均学分绩点"
        float attendance_rate "出勤率"
        int study_time "每日学习时长"
        float assignment_completion_rate "作业完成率"
        bool is_at_risk "是否预警"
        int risk_level "预警等级"
        bool is_active "是否激活"
        bool is_staff "是否员工"
        bool is_superuser "是否超级用户"
        datetime created_at
        datetime updated_at
    }

    Course ||--o{ RawData : "包含"
    Course ||--o{ ProcessedData : "包含"
    Course ||--o{ WarningRecord : "涉及"
    Course {
        int id PK
        string name "课程名称"
        string course_code UK "课程代码"
        float credit "学分"
        string semester "学期"
    }

    RawData {
        int id PK
        int student_id FK "学生"
        int course_id FK "课程"
        date date "日期"
        bool is_attended "是否出勤"
        datetime attendance_time "签到时间"
        int video_watched_duration "视频观看时长"
        int video_total_duration "视频总时长"
        float assignment_score "作业得分"
        float assignment_total_score "作业总分"
        datetime submission_time "作业提交时间"
        float regular_score "平时成绩"
        float final_score "期末成绩"
        datetime created_at
        datetime updated_at
    }

    ProcessedData ||--|| RawData : "基于"
    ProcessedData ||--o{ WarningRecord : "生成"
    ProcessedData {
        int id PK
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
        datetime created_at
        datetime updated_at
    }

    WarningRecord {
        int id PK
        int student_id FK "学生"
        int course_id FK "课程"
        int processed_data_id FK "关联数据"
        date warning_date "预警日期"
        text warning_content "预警内容"
        int risk_level "风险等级"
        string status "处理状态"
        float attendance_rate "出勤率"
        float video_completion_rate "视频完成度"
        float assignment_completion_rate "作业完成度"
        float regular_score "平时成绩"
        float risk_score "风险得分"
        int handler_id FK "处理人"
        datetime handling_time "处理时间"
        text handling_comment "处理意见"
        datetime created_at
        datetime updated_at
    }

    CustomUser ||--o{ CustomUser : "处理"
    WarningRecord }o--|| CustomUser : "由谁处理"
```

## 实体说明

### 1. CustomUser（用户实体）
存储系统中的所有用户信息，包括学生、教师和管理员。

**主要字段**：
- 基本信息：用户名、密码、邮箱、角色、性别、年龄
- 身份标识：学号（学生）、教师工号（教师）
- 学习信息：年级、专业、院系、职称、研究方向
- 学习表现：平均学分绩点、出勤率、每日学习时长、作业完成率
- 预警状态：是否处于预警状态、预警等级

### 2. Course（课程实体）
存储课程信息。

**主要字段**：
- 课程名称、课程代码（唯一）、学分、学期

### 3. RawData（原始数据实体）
存储学生的学习行为原始记录。

**主要字段**：
- 关联学生和课程
- 出勤数据：是否出勤、签到时间
- 视频学习数据：观看时长、总时长
- 作业数据：作业得分、作业总分、提交时间
- 成绩数据：平时成绩、期末成绩

### 4. ProcessedData（处理后数据实体）
存储经过统计分析处理后的学习数据。

**主要字段**：
- 关联学生和课程
- 统计指标：出勤率、视频完成度、作业完成度
- 成绩：平时成绩、期末成绩
- 风险评估：风险得分、预警等级

### 5. WarningRecord（预警记录实体）
存储学业预警记录。

**主要字段**：
- 关联学生、课程和处理后数据
- 预警详情：预警日期、预警内容、风险等级、处理状态
- 预警指标：出勤率、视频完成度、作业完成度、平时成绩、风险得分
- 处理信息：处理人、处理时间、处理意见

## 关系说明

- **CustomUser : RawData** = 1:N（一个学生可以有多条原始数据记录）
- **CustomUser : ProcessedData** = 1:N（一个学生可以有多条处理后数据）
- **CustomUser : WarningRecord** = 1:N（一个学生可以有多条预警记录）
- **Course : RawData** = 1:N（一个课程可以有多条原始数据）
- **Course : ProcessedData** = 1:N（一个课程可以有多条处理后数据）
- **Course : WarningRecord** = 1:N（一个课程可以有多条预警记录）
- **ProcessedData : WarningRecord** = 1:N（一条处理后数据可以生成多条预警记录）
- **CustomUser : WarningRecord** = 1:N（一个处理人可以处理多条预警记录）