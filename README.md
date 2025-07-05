# 过期产品监管系统

一个用于监管蛋糕店散装食品过期时间的完整解决方案。

## 功能特点

### 核心功能
- **产品管理**: 添加、查看、编辑和删除产品信息
- **图片上传**: 支持产品图片和标签图片上传
- **OCR识别**: 自动识别标签图片中的生产日期和过期日期
- **过期监控**: 实时监控产品过期状态，自动发送提醒
- **多店铺管理**: 支持管理多个店铺的产品
- **组织架构**: 支持多层级用户权限管理（管理员、经理、员工）

### 通知功能
- **微信通知**: 通过微信企业号发送过期提醒
- **短信通知**: 通过短信服务发送过期提醒
- **定时任务**: 自动检查过期产品并发送通知

### 用户权限
- **管理员**: 拥有系统最高权限，可管理所有用户和店铺
- **经理**: 可管理指定店铺的产品和员工
- **员工**: 只能管理自己创建的产品

## 系统架构

```
过期产品监管系统/
├── app/                    # 后端应用
│   ├── models.py          # 数据库模型
│   ├── schemas.py         # Pydantic模型
│   ├── database.py        # 数据库配置
│   ├── main.py           # 主应用文件
│   ├── routers/          # API路由
│   │   ├── auth.py       # 认证相关API
│   │   └── products.py   # 产品管理API
│   └── services/         # 服务层
│       ├── ocr_service.py      # OCR识别服务
│       ├── notification_service.py  # 通知服务
│       └── scheduler_service.py     # 任务调度服务
├── frontend/             # 前端界面
│   └── index.html       # 主页面
├── uploads/             # 上传文件目录
├── requirements.txt     # Python依赖
├── .env.example        # 环境变量示例
└── README.md           # 项目说明
```

## 快速开始

### 1. 环境要求
- Python 3.8+
- 现代浏览器（Chrome、Firefox等）

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 配置环境变量
```bash
cp .env.example .env
# 编辑 .env 文件，配置数据库、微信、短信等参数
```

### 4. 启动应用
```bash
python -m app.main
```

应用将在 http://localhost:8000 启动

### 5. 访问前端界面
打开浏览器访问: http://localhost:8000/frontend/index.html

默认管理员账号:
- 用户名: `admin`
- 密码: `admin123`

## 使用说明

### 1. 用户登录
- 使用默认管理员账号登录
- 或者注册新用户账号

### 2. 添加产品
1. 点击"添加产品"选项卡
2. 填写产品基本信息（名称、编号、类别等）
3. 上传产品图片（必需）
4. 上传标签图片（可选）
5. 如果上传了标签图片，可以点击"OCR识别日期"自动识别日期
6. 设置生产日期和过期日期
7. 点击"创建产品"

### 3. 查看产品
- 在"产品管理"选项卡中查看所有产品
- 可以按状态、类别进行筛选
- 产品卡片会根据过期状态显示不同颜色

### 4. 监控过期产品
- 在"仪表板"中查看系统统计信息
- 查看即将过期的产品列表
- 系统会自动发送过期提醒

### 5. 产品状态管理
- **活跃**: 正常状态的产品
- **即将过期**: 7天内过期的产品
- **已过期**: 已经过期的产品
- **已消费**: 手动标记为已消费的产品

## API文档

启动应用后，访问 http://localhost:8000/docs 查看完整的API文档。

### 主要API端点

#### 认证相关
- `POST /auth/register` - 用户注册
- `POST /auth/token` - 用户登录
- `GET /auth/me` - 获取当前用户信息

#### 产品管理
- `GET /products/` - 获取产品列表
- `POST /products/` - 创建产品
- `GET /products/{id}` - 获取产品详情
- `PUT /products/{id}` - 更新产品
- `DELETE /products/{id}` - 删除产品
- `POST /products/upload-image` - 上传图片并OCR识别

#### 系统统计
- `GET /stats` - 获取系统统计信息
- `GET /health` - 健康检查

## 配置说明

### 环境变量配置

```env
# 数据库配置
DATABASE_URL=sqlite:///./expiry_monitor.db

# JWT配置
SECRET_KEY=your-secret-key-change-this-in-production

# 微信企业号配置
WECHAT_CORPID=your-wechat-corpid
WECHAT_CORPSECRET=your-wechat-corpsecret
WECHAT_AGENTID=your-wechat-agentid

# 短信配置
SMS_ACCESS_KEY=your-sms-access-key
SMS_ACCESS_SECRET=your-sms-access-secret
SMS_SIGN_NAME=your-sms-sign-name
SMS_TEMPLATE_CODE=your-sms-template-code
```

### 微信通知配置

1. 申请微信企业号
2. 创建应用并获取相关参数
3. 配置环境变量中的微信相关参数
4. 员工需要关注企业号并设置微信ID

### 短信通知配置

1. 申请短信服务（如阿里云短信）
2. 获取API密钥和签名
3. 配置环境变量中的短信相关参数

## 定时任务

系统包含以下定时任务：

- **过期检查**: 每小时检查一次过期产品
- **每日汇总**: 每天上午9点发送汇总报告
- **数据清理**: 每天凌晨2点清理过期数据

## 数据库结构

### 主要表结构

- `users`: 用户表
- `stores`: 店铺表
- `products`: 产品表
- `reminder_logs`: 提醒日志表

## 开发指南

### 添加新功能

1. **数据模型**: 在 `app/models.py` 中定义数据模型
2. **API模式**: 在 `app/schemas.py` 中定义Pydantic模型
3. **API路由**: 在 `app/routers/` 中添加API路由
4. **服务层**: 在 `app/services/` 中添加业务逻辑
5. **前端界面**: 在 `frontend/` 中更新界面

### 扩展OCR功能

当前使用PaddleOCR进行文字识别，可以通过以下方式扩展：

1. 添加更多日期格式识别
2. 支持其他语言识别
3. 集成其他OCR服务

### 扩展通知功能

可以添加更多通知渠道：

1. 邮件通知
2. 钉钉通知
3. 其他即时通讯工具

## 部署说明

### 开发环境
```bash
python -m app.main
```

### 生产环境
```bash
# 使用gunicorn部署
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Docker部署
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["python", "-m", "app.main"]
```

## 故障排除

### 常见问题

1. **OCR识别失败**
   - 检查图片格式是否支持
   - 确保图片清晰度足够
   - 检查PaddleOCR安装是否正确

2. **通知发送失败**
   - 检查微信企业号配置
   - 检查短信服务配置
   - 查看日志文件

3. **权限问题**
   - 检查用户角色设置
   - 确认店铺分配关系

### 日志查看

系统日志会输出到控制台，可以通过以下方式查看：

```bash
# 查看应用日志
tail -f app.log

# 查看错误日志
grep ERROR app.log
```

## 贡献指南

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 创建Pull Request

## 许可证

本项目采用MIT许可证。

## 联系方式

如有问题或建议，请提交Issue或联系开发团队。

---

## 更新日志

### v1.0.0 (2024-01-01)
- 初始版本发布
- 基础产品管理功能
- OCR识别功能
- 通知系统
- 用户权限管理

---

*注意：本系统仅供学习和参考使用，生产环境使用请进行充分测试和安全评估。*
