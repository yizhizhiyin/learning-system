# 用户注册时序图

```mermaid
sequenceDiagram
    participant User as 用户
    participant View as 注册视图(register)
    participant DB as 数据库
    participant Group as 权限组管理

    User->>View: GET /register/ (访问注册页面)
    View-->>User: 返回注册表单页面

    User->>View: POST /register/ (提交注册信息)
    Note over User,View: 提交 username、student_id、password、email、department、major、grade、gender
    
    View->>DB: 检查用户名是否已存在
    alt 用户名已存在
        DB-->>View: 返回存在
        View->>View: 添加错误信息
    else 用户名可用
        DB-->>View: 返回不存在
    end
    
    View->>DB: 检查学号是否已存在
    alt 学号已存在
        DB-->>View: 返回存在
        View->>View: 添加错误信息
    else 学号可用
        DB-->>View: 返回不存在
    end
    
    View->>DB: 检查邮箱是否已被使用
    alt 邮箱已被使用
        DB-->>View: 返回存在
        View->>View: 添加错误信息
    else 邮箱可用
        DB-->>View: 返回不存在
    end
    
    alt 存在错误
        View-->>User: 返回错误信息
    else 验证通过
        View->>DB: 创建新用户
        DB-->>View: 返回用户对象
        
        alt 是新用户且角色为学生
            View->>Group: 检查学生权限组是否存在
            alt 学生组不存在
                Group->>DB: 创建学生权限组
                DB-->>Group: 保存成功
                Group->>DB: 添加基本权限到学生组
                DB-->>Group: 保存成功
            else 学生组存在
                Group-->>View: 返回学生组
            end
            View->>DB: 将用户添加到学生组
            DB-->>View: 保存成功
        end
        
        View-->>User: 返回成功信息和重定向URL
    end

    User->>View: 重定向到登录页面
    View-->>User: 返回登录页面
```

## 注册流程说明

1. **访问注册页面**：用户通过浏览器访问 `/register/` 路径，获取注册表单。

2. **提交注册信息**：用户填写完整的注册信息后提交表单，包括用户名、学号、密码、邮箱、院系、专业、年级和性别。

3. **数据验证**：
   - 检查用户名是否已存在
   - 检查学号是否已存在
   - 检查邮箱是否已被使用

4. **创建用户**：
   - 验证通过后，创建新用户，默认角色为学生
   - 保存用户信息到数据库

5. **权限设置**：
   - 如果是新用户且角色为学生，检查学生权限组是否存在
   - 如果学生组不存在，创建学生组并添加基本权限
   - 将用户添加到学生组

6. **返回结果**：
   - 注册成功：返回成功信息和重定向到登录页面的URL
   - 注册失败：返回错误信息

7. **重定向**：用户被重定向到登录页面，完成注册流程。

## 异常处理

- **用户名已存在**：返回错误信息 "用户名已存在"
- **学号已存在**：返回错误信息 "学号已存在"
- **邮箱已被使用**：返回错误信息 "邮箱已被使用"
- **其他错误**：返回错误信息，包含具体的异常信息

## 安全措施

- 数据验证确保用户输入的唯一性
- 密码通过 `create_user` 方法保存，确保密码安全
- 权限管理确保用户只能访问其有权限的功能
- 异常处理确保系统稳定性，同时向用户提供友好的错误信息