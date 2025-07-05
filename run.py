#!/usr/bin/env python3
"""
过期产品监管系统启动脚本
"""
import os
import sys
import subprocess
from pathlib import Path

def check_dependencies():
    """检查依赖是否安装"""
    print("检查依赖...")
    try:
        import fastapi
        import uvicorn
        import sqlalchemy
        import pydantic
        print("✓ 核心依赖已安装")
    except ImportError as e:
        print(f"✗ 缺少依赖: {e}")
        print("请运行: pip install -r requirements.txt")
        return False
    return True

def create_directories():
    """创建必要的目录"""
    directories = [
        "uploads",
        "logs",
        "app/routers",
        "app/services"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✓ 创建目录: {directory}")

def setup_environment():
    """设置环境变量"""
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if not env_file.exists() and env_example.exists():
        print("创建环境变量文件...")
        env_file.write_text(env_example.read_text())
        print("✓ 已创建 .env 文件，请根据需要修改配置")
    elif env_file.exists():
        print("✓ 环境变量文件已存在")
    else:
        print("⚠ 未找到环境变量配置文件")

def main():
    """主函数"""
    print("=" * 50)
    print("过期产品监管系统")
    print("=" * 50)
    
    # 检查依赖
    if not check_dependencies():
        sys.exit(1)
    
    # 创建目录
    create_directories()
    
    # 设置环境
    setup_environment()
    
    # 启动应用
    print("\n启动应用...")
    print("访问地址: http://localhost:8000")
    print("前端界面: http://localhost:8000/static/index.html")
    print("API文档: http://localhost:8000/docs")
    print("按 Ctrl+C 停止应用\n")
    
    try:
        # 启动FastAPI应用
        os.system("python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload")
    except KeyboardInterrupt:
        print("\n应用已停止")
    except Exception as e:
        print(f"启动失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()