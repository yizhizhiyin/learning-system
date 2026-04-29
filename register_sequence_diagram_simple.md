# 用户注册时序图（简洁版）

```mermaid
sequenceDiagram
    participant User as 用户
    participant View as 注册视图
    participant DB as 数据库

    User->>View: 访问注册页面
    View-->>User: 返回注册表单

    User->>View: 提交注册信息
    Note over User,View: 提交用户名、学号、密码等信息
    
    View->>DB: 验证数据唯一性
    alt 数据已存在
        DB-->>View: 返回冲突信息
        View-->>User: 显示错误信息
    else 数据可用
        DB-->>View: 返回验证通过
        
        View->>DB: 创建新用户
        DB-->>View: 返回用户对象
        
        View->>DB: 设置用户权限
        DB-->>View: 权限设置完成
        
        View-->>User: 返回成功信息
    end

    User->>View: 重定向到登录页面
    View-->>User: 返回登录页面
```

## 注册流程说明

1. **访问注册页面**：用户通过浏览器访问注册页面，获取注册表单。

2. **提交注册信息**：用户填写完整的注册信息后提交表单。

3. **数据验证**：
   - 检查用户名、学号、邮箱是否已存在
   - 验证通过后创建新用户

4. **权限设置**：
   - 为新用户设置相应的权限
   - 学生用户自动添加到学生权限组

5. **返回结果**：
   - 注册成功：返回成功信息并重定向到登录页面
   - 注册失败：返回错误信息

6. **重定向**：用户被重定向到登录页面，完成注册流程。