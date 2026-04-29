# 系统管理时序图

```mermaid
sequenceDiagram
    participant Admin as 系统管理员
    participant DjangoAdmin as Django Admin界面
    participant UserModel as 用户模型(CustomUser)
    participant AuthBackend as 认证后端(CustomAuthBackend)
    participant DB as 数据库
    participant Group as 权限组

    rect rgb(200, 220, 240)
        Note over Admin,DB: 用户管理流程
        Admin->>DjangoAdmin: 访问用户管理页面
        DjangoAdmin-->>Admin: 显示用户列表
        
        alt 添加用户
            Admin->>DjangoAdmin: 点击"添加用户"按钮
            DjangoAdmin-->>Admin: 显示用户添加表单
            Admin->>DjangoAdmin: 填写用户信息并提交
            DjangoAdmin->>DB: 检查用户名/学号/工号是否已存在
            DB-->>DjangoAdmin: 返回检查结果
            
            alt 存在冲突
                DjangoAdmin-->>Admin: 显示错误信息
            else 验证通过
                DjangoAdmin->>UserModel: 创建新用户
                UserModel->>DB: 保存用户信息
                
                alt 新用户是学生
                    UserModel->>Group: 检查学生权限组
                    alt 学生组不存在
                        Group->>DB: 创建学生权限组
                        DB-->>Group: 保存成功
                        Group->>DB: 添加基本权限
                        DB-->>Group: 保存成功
                    end
                    UserModel->>DB: 将用户添加到学生组
                    DB-->>UserModel: 保存成功
                end
                
                DB-->>DjangoAdmin: 保存成功
                DjangoAdmin-->>Admin: 显示添加成功信息
            end
        end
        
        alt 编辑用户
            Admin->>DjangoAdmin: 点击"编辑用户"按钮
            DjangoAdmin-->>Admin: 显示用户编辑表单
            Admin->>DjangoAdmin: 修改用户信息并提交
            DjangoAdmin->>DB: 保存修改
            DB-->>DjangoAdmin: 保存成功
            DjangoAdmin-->>Admin: 显示编辑成功信息
        end
        
        alt 删除用户
            Admin->>DjangoAdmin: 选择用户并点击"删除"按钮
            DjangoAdmin-->>Admin: 显示确认删除对话框
            Admin->>DjangoAdmin: 确认删除
            DjangoAdmin->>DB: 删除用户
            DB-->>DjangoAdmin: 删除成功
            DjangoAdmin-->>Admin: 显示删除成功信息
        end
    end

    rect rgb(220, 240, 200)
        Note over Admin,DB: 权限管理流程
        Admin->>DjangoAdmin: 访问权限管理页面
        DjangoAdmin-->>Admin: 显示权限组列表
        
        alt 管理权限组
            Admin->>DjangoAdmin: 选择权限组并点击"编辑"
            DjangoAdmin-->>Admin: 显示权限组编辑表单
            Admin->>DjangoAdmin: 修改权限组权限并提交
            DjangoAdmin->>DB: 保存权限组修改
            DB-->>DjangoAdmin: 保存成功
            DjangoAdmin-->>Admin: 显示修改成功信息
        end
        
        alt 分配用户到权限组
            Admin->>DjangoAdmin: 编辑用户
            DjangoAdmin-->>Admin: 显示用户编辑表单
            Admin->>DjangoAdmin: 选择权限组并提交
            DjangoAdmin->>DB: 保存用户权限组分配
            DB-->>DjangoAdmin: 保存成功
            DjangoAdmin-->>Admin: 显示修改成功信息
        end
    end

    rect rgb(240, 200, 220)
        Note over Admin,DB: 系统配置流程
        Admin->>DjangoAdmin: 访问站点管理页面
        DjangoAdmin-->>Admin: 显示站点配置表单
        Admin->>DjangoAdmin: 修改站点配置并提交
        DjangoAdmin->>DB: 保存站点配置
        DB-->>DjangoAdmin: 保存成功
        DjangoAdmin-->>Admin: 显示修改成功信息
    end

    rect rgb(200, 240, 220)
        Note over Admin,DB: 登录权限验证流程
        Admin->>AuthBackend: 登录系统
        AuthBackend->>DB: 查询用户信息
        DB-->>AuthBackend: 返回用户对象
        AuthBackend->>AuthBackend: 验证密码
        AuthBackend->>AuthBackend: 检查用户角色和权限
        AuthBackend-->>Admin: 返回认证结果
        
        alt 认证成功
            DjangoAdmin-->>Admin: 显示管理界面
        else 认证失败
            DjangoAdmin-->>Admin: 显示登录失败信息
        end
    end
```

## 系统管理流程说明

### 1. 用户管理流程

- **访问路径**：Django Admin 界面的用户管理页面
- **功能**：
  - 添加用户：填写用户基本信息，包括用户名、密码、角色、邮箱等
  - 编辑用户：修改用户信息
  - 删除用户：删除不需要的用户账号
- **权限控制**：
  - 只有管理员可以添加、编辑、删除用户
  - 教师和学生只能查看自己的信息
- **自动处理**：
  - 新用户创建时，根据角色自动设置相应的权限
  - 学生用户自动添加到学生权限组

### 2. 权限管理流程

- **访问路径**：Django Admin 界面的权限管理页面
- **功能**：
  - 管理权限组：创建、编辑、删除权限组
  - 分配权限：为权限组分配具体权限
  - 用户权限分配：将用户分配到相应的权限组
- **权限控制**：
  - 只有管理员可以管理权限组
  - 教师和学生不能修改权限设置

### 3. 系统配置流程

- **访问路径**：Django Admin 界面的站点管理页面
- **功能**：
  - 修改站点标题和头部信息
  - 配置系统基本参数
- **权限控制**：
  - 只有管理员可以修改系统配置

### 4. 登录权限验证流程

- **访问路径**：`/admin/login/`
- **功能**：
  - 验证用户身份
  - 检查用户角色和权限
  - 控制用户访问权限
- **权限验证**：
  - 学生：只能查看自己的学习数据和预警信息
  - 教师：可以管理数据、查看所有学生的学习数据和预警信息
  - 管理员：拥有所有权限

## 权限说明

| 功能 | 管理员 | 教师 | 学生 |
|------|--------|------|------|
| 用户管理 | ✓ | - | - |
| 权限管理 | ✓ | - | - |
| 系统配置 | ✓ | - | - |
| 数据管理 | ✓ | ✓ | - |
| 数据画像 | ✓ | ✓ | ✓（仅自己的数据）|
| 学业预警 | ✓ | ✓ | ✓（仅自己的预警）|

## 技术实现

- **用户模型**：`CustomUser` 继承自 `AbstractUser`，添加了角色、学号/工号等字段
- **认证后端**：`CustomAuthBackend` 实现了基于角色的认证逻辑
- **权限控制**：使用 Django 的内置权限系统，结合自定义的角色权限检查
- **权限组**：为学生创建默认的权限组，分配基本的查看权限