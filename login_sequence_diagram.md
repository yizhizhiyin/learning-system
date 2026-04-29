# 用户登录时序图

```mermaid
sequenceDiagram
    participant User as 用户
    participant View as 登录视图(custom_login)
    participant Auth as 认证后端(CustomAuthBackend)
    participant DB as 数据库
    participant Session as 会话管理

    User->>View: GET /admin/login/ (访问登录页面)
    View-->>User: 返回登录表单页面

    User->>View: POST /admin/login/ (提交登录信息)
    Note over User,View: 提交 username、password、role
    
    View->>View: 验证必填字段
    alt 字段不完整
        View-->>User: 返回错误信息
    else 字段完整
        View->>Auth: authenticate(username, password, role)
        
        Auth->>DB: 查询用户
        alt 用户不存在
            DB-->>Auth: 返回空
            Auth-->>View: 抛出ValueError(账号不存在)
            View-->>User: 返回错误信息
        else 用户存在
            DB-->>Auth: 返回用户对象
            Auth->>Auth: 验证密码
            alt 密码错误
                Auth-->>View: 抛出ValueError(密码错误)
                View-->>User: 返回错误信息
            else 密码正确
                Auth->>Auth: 检查用户状态
                alt 用户被禁用
                    Auth-->>View: 抛出PermissionError(账号被禁用)
                    View-->>User: 返回错误信息
                else 用户活跃
                    Auth->>DB: 自动设置staff权限(如果需要)
                    DB-->>Auth: 保存成功
                    Auth-->>View: 返回用户对象
                    
                    View->>Session: login(request, user)
                    Session->>Session: 创建会话
                    
                    View->>View: 确定重定向URL
                    alt 超级用户
                        View-->>User: 返回成功响应(重定向到/admin/)
                    else 教师
                        View-->>User: 返回成功响应(重定向到/admin/)
                    else 学生
                        View-->>User: 返回成功响应(重定向到/admin/)
                    end
                end
            end
        end
    end

    User->>View: 重定向到目标页面
    View-->>User: 返回目标页面
```

## 登录流程说明

1. **访问登录页面**：用户通过浏览器访问 `/admin/login/` 路径，获取登录表单。

2. **提交登录信息**：用户填写用户名、密码和角色（学生/教师/管理员）后提交表单。

3. **表单验证**：登录视图首先验证所有必填字段是否完整。

4. **用户认证**：
   - 调用 `authenticate` 函数，将用户名、密码和角色传递给 `CustomAuthBackend`。
   - 根据角色不同，查询方式也不同：
     - 学生：通过用户名或学号查询
     - 教师：通过用户名或工号查询
     - 管理员：通过用户名查询
   - 验证密码是否正确。
   - 检查用户是否处于活跃状态。
   - 为学生和教师自动设置 staff 权限（如果尚未设置）。

5. **登录处理**：
   - 认证成功后，调用 `login` 函数创建会话。
   - 根据用户类型确定重定向 URL（目前所有用户都重定向到 `/admin/`）。

6. **重定向**：用户被重定向到目标页面，完成登录流程。

## 异常处理

- **字段不完整**：返回错误信息 "请填写所有必填字段"。
- **账号不存在**：根据角色返回不同的错误信息，如 "学号/用户名不存在"。
- **密码错误**：返回错误信息 "密码错误"。
- **账号被禁用**：返回错误信息 "该账号已被禁用"。
- **其他错误**：返回错误信息 "登录失败，请稍后重试"。

## 安全措施

- 使用 `@ensure_csrf_cookie` 装饰器确保 CSRF 保护。
- 密码通过 `check_password` 方法验证，确保密码安全。
- 对用户状态进行验证，确保禁用的账号无法登录。
- 异常处理确保系统稳定性，同时向用户提供友好的错误信息。