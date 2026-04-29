# 学业预警时序图（简洁版）

```mermaid
sequenceDiagram
    participant Teacher as 教师/管理员
    participant View as 预警视图
    participant DB as 数据库

    Teacher->>View: 访问预警统计页面
    View-->>Teacher: 显示预警统计页面

    Teacher->>View: 点击"执行预警分析"按钮
    View->>DB: 获取处理后数据
    DB-->>View: 返回数据
    View->>View: 执行决策树分析
    View->>DB: 保存预警记录
    DB-->>View: 保存成功
    View-->>Teacher: 显示分析完成信息

    Teacher->>View: 查看预警统计
    View->>DB: 查询预警数据
    DB-->>View: 返回统计数据
    View-->>Teacher: 显示预警统计结果
```