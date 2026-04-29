# 系统管理时序图（简洁版）

```mermaid
sequenceDiagram
    participant Admin as 系统管理员
    participant DjangoAdmin as Django Admin界面
    participant DB as 数据库

    Admin->>DjangoAdmin: 访问系统管理页面
    DjangoAdmin-->>Admin: 显示管理界面

    Admin->>DjangoAdmin: 添加/编辑/删除用户
    DjangoAdmin->>DB: 保存用户信息
    DB-->>DjangoAdmin: 保存成功
    DjangoAdmin-->>Admin: 显示操作结果

    Admin->>DjangoAdmin: 管理权限组
    DjangoAdmin->>DB: 保存权限设置
    DB-->>DjangoAdmin: 保存成功
    DjangoAdmin-->>Admin: 显示操作结果
```