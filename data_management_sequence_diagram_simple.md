# 数据管理时序图（简洁版）

```mermaid
sequenceDiagram
    participant Teacher as 教师/管理员
    participant Admin as 管理界面
    participant DB as 数据库

    Teacher->>Admin: 访问数据管理页面
    Admin-->>Teacher: 显示数据列表

    Teacher->>Admin: 添加/编辑数据
    Admin->>DB: 保存数据
    DB-->>Admin: 保存成功
    Admin-->>Teacher: 显示操作结果

    Teacher->>Admin: 点击"处理数据"按钮
    Admin->>Admin: 计算统计指标和风险分数
    Admin->>DB: 保存处理后数据
    DB-->>Admin: 处理完成
    Admin-->>Teacher: 显示处理结果
```