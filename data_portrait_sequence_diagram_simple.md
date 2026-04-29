# 数据画像时序图（简洁版）

```mermaid
sequenceDiagram
    participant User as 用户
    participant View as 数据画像视图
    participant DB as 数据库

    User->>View: 访问数据画像页面
    View->>DB: 查询处理后数据
    DB-->>View: 返回数据
    View->>View: 处理数据并生成图表
    View-->>User: 显示数据分析图表

    User->>View: 切换不同分析页面
    View->>DB: 查询对应数据
    DB-->>View: 返回数据
    View->>View: 处理数据并生成图表
    View-->>User: 显示新的分析图表
```