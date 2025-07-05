import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
import os

from app.database import init_db, get_db
from app.routers import auth, products, stores
from app.services.scheduler_service import scheduler_service
from app.models import User
from app.routers.auth import get_password_hash

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时执行
    logger.info("正在启动过期产品监管系统...")
    
    # 初始化数据库
    init_db()
    
    # 创建默认管理员用户
    db = next(get_db())
    admin_user = db.query(User).filter(User.username == "admin").first()
    if not admin_user:
        admin_user = User(
            username="admin",
            email="admin@example.com",
            hashed_password=get_password_hash("admin123"),
            full_name="系统管理员",
            role="admin",
            is_active=True
        )
        db.add(admin_user)
        db.commit()
        logger.info("创建默认管理员用户: admin/admin123")
    
    db.close()
    
    yield
    
    # 关闭时执行
    logger.info("正在关闭过期产品监管系统...")
    scheduler_service.stop()

app = FastAPI(
    title="过期产品监管系统",
    description="用于监管蛋糕店散装食品过期时间的系统",
    version="1.0.0",
    lifespan=lifespan
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境中应该设置具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件
os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# 注册路由
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(stores.router)

@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "过期产品监管系统 API",
        "version": "1.0.0",
        "status": "运行中"
    }

@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}

@app.get("/stats")
async def get_stats(db: Session = Depends(get_db)):
    """获取系统统计信息"""
    from fastapi import Depends
    from app.models import Product, Store, User
    from app.schemas import DashboardStats
    from datetime import datetime, timedelta
    
    current_date = datetime.now().date()
    
    # 统计数据
    total_products = db.query(Product).count()
    active_products = db.query(Product).filter(Product.status == "active").count()
    expired_products = db.query(Product).filter(Product.status == "expired").count()
    
    # 即将过期的产品（7天内）
    expiring_soon = db.query(Product).filter(
        Product.status == "active",
        Product.expiry_date >= current_date,
        Product.expiry_date <= current_date + timedelta(days=7)
    ).count()
    
    total_stores = db.query(Store).filter(Store.is_active == True).count()
    total_users = db.query(User).filter(User.is_active == True).count()
    
    return DashboardStats(
        total_products=total_products,
        active_products=active_products,
        expired_products=expired_products,
        expiring_soon=expiring_soon,
        total_stores=total_stores,
        total_users=total_users
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)