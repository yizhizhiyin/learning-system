# 用户登录时序图（简洁版）

```mermaid
sequenceDiagram
    participant User as 用户
    participant View as 登录视图
    participant Auth as 认证后端
    participant DB as 数据库

    User->>View: 访问登录页面
    View-->>User: 返回登录表单

    User->>View: 提交登录信息
    View->>Auth: 验证用户身份
    Auth->>DB: 查询用户
    DB-->>Auth: 返回用户信息
    Auth->>Auth: 验证密码
    Auth-->>View: 返回认证结果

    alt 认证成功
        View->>View: 创建会话
        View-->>User: 返回成功并重定向
    else 认证失败
        View-->>User: 返回错误信息
    end
```