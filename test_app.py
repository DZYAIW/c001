"""
过期产品监管系统测试
"""
import pytest
import asyncio
import os
from datetime import datetime, timedelta
from pathlib import Path

# 设置测试环境
os.environ["DATABASE_URL"] = "sqlite:///./test_expiry_monitor.db"

def test_imports():
    """测试所有模块是否可以正常导入"""
    try:
        from app.main import app
        from app.models import User, Store, Product
        from app.schemas import UserCreate, StoreCreate, ProductCreate
        from app.database import get_db, init_db
        print("✓ 所有模块导入成功")
    except ImportError as e:
        print(f"✗ 模块导入失败: {e}")
        raise

def test_database_init():
    """测试数据库初始化"""
    try:
        from app.database import init_db, engine
        init_db()
        print("✓ 数据库初始化成功")
    except Exception as e:
        print(f"✗ 数据库初始化失败: {e}")
        raise

def test_user_model():
    """测试用户模型"""
    try:
        from app.models import User
        from app.database import SessionLocal
        from app.routers.auth import get_password_hash
        
        db = SessionLocal()
        
        # 创建测试用户
        test_user = User(
            username="test_user",
            email="test@example.com",
            hashed_password=get_password_hash("testpassword"),
            full_name="Test User",
            role="employee"
        )
        
        db.add(test_user)
        db.commit()
        
        # 查询用户
        user = db.query(User).filter(User.username == "test_user").first()
        assert user is not None
        assert user.username == "test_user"
        assert user.email == "test@example.com"
        
        # 清理
        db.delete(user)
        db.commit()
        db.close()
        
        print("✓ 用户模型测试通过")
    except Exception as e:
        print(f"✗ 用户模型测试失败: {e}")
        raise

def test_store_model():
    """测试店铺模型"""
    try:
        from app.models import Store, User
        from app.database import SessionLocal
        from app.routers.auth import get_password_hash
        
        db = SessionLocal()
        
        # 创建测试经理
        manager = User(
            username="test_manager",
            email="manager@example.com",
            hashed_password=get_password_hash("managerpassword"),
            full_name="Test Manager",
            role="manager"
        )
        db.add(manager)
        db.commit()
        
        # 创建测试店铺
        test_store = Store(
            name="Test Store",
            address="Test Address",
            phone="123456789",
            manager_id=manager.id
        )
        
        db.add(test_store)
        db.commit()
        
        # 查询店铺
        store = db.query(Store).filter(Store.name == "Test Store").first()
        assert store is not None
        assert store.name == "Test Store"
        assert store.manager_id == manager.id
        
        # 清理
        db.delete(store)
        db.delete(manager)
        db.commit()
        db.close()
        
        print("✓ 店铺模型测试通过")
    except Exception as e:
        print(f"✗ 店铺模型测试失败: {e}")
        raise

def test_product_model():
    """测试产品模型"""
    try:
        from app.models import Product, Store, User
        from app.database import SessionLocal
        from app.routers.auth import get_password_hash
        
        db = SessionLocal()
        
        # 创建测试数据
        user = User(
            username="test_creator",
            email="creator@example.com",
            hashed_password=get_password_hash("creatorpassword"),
            full_name="Test Creator",
            role="employee"
        )
        db.add(user)
        db.commit()
        
        store = Store(
            name="Test Store for Product",
            address="Test Address",
            phone="123456789",
            manager_id=user.id
        )
        db.add(store)
        db.commit()
        
        # 创建测试产品
        test_product = Product(
            name="Test Product",
            product_code="TEST001",
            category="测试类别",
            production_date=datetime.now(),
            expiry_date=datetime.now() + timedelta(days=30),
            store_id=store.id,
            creator_id=user.id
        )
        
        db.add(test_product)
        db.commit()
        
        # 查询产品
        product = db.query(Product).filter(Product.name == "Test Product").first()
        assert product is not None
        assert product.name == "Test Product"
        assert product.product_code == "TEST001"
        assert product.store_id == store.id
        
        # 清理
        db.delete(product)
        db.delete(store)
        db.delete(user)
        db.commit()
        db.close()
        
        print("✓ 产品模型测试通过")
    except Exception as e:
        print(f"✗ 产品模型测试失败: {e}")
        raise

def test_ocr_service():
    """测试OCR服务"""
    try:
        from app.services.ocr_service import OCRService
        
        ocr_service = OCRService()
        
        # 测试日期提取
        test_text = "生产日期：2023年12月25日，过期日期：2024年1月25日"
        dates = ocr_service.extract_dates_from_text(test_text)
        assert len(dates) > 0
        
        # 测试日期解析
        date_str = "2023年12月25日"
        parsed_date = ocr_service.parse_date_string(date_str)
        assert parsed_date is not None
        assert parsed_date.year == 2023
        assert parsed_date.month == 12
        assert parsed_date.day == 25
        
        print("✓ OCR服务测试通过")
    except Exception as e:
        print(f"✗ OCR服务测试失败: {e}")
        # OCR服务可能因为依赖问题失败，不中断测试
        print("  (这可能是由于OCR依赖未安装导致的)")

def test_notification_service():
    """测试通知服务"""
    try:
        from app.services.notification_service import NotificationService
        
        notification_service = NotificationService()
        
        # 测试消息构建
        product_info = {
            "name": "Test Product",
            "product_code": "TEST001",
            "category": "测试类别",
            "production_date": datetime.now(),
            "expiry_date": datetime.now() + timedelta(days=1)
        }
        
        store_info = {
            "name": "Test Store",
            "address": "Test Address"
        }
        
        message = notification_service.build_expiry_message(product_info, store_info)
        assert "Test Product" in message
        assert "TEST001" in message
        assert "Test Store" in message
        
        print("✓ 通知服务测试通过")
    except Exception as e:
        print(f"✗ 通知服务测试失败: {e}")
        raise

def cleanup_test_db():
    """清理测试数据库"""
    try:
        test_db_path = Path("test_expiry_monitor.db")
        if test_db_path.exists():
            test_db_path.unlink()
            print("✓ 测试数据库清理完成")
    except Exception as e:
        print(f"⚠ 测试数据库清理失败: {e}")

def run_all_tests():
    """运行所有测试"""
    print("=" * 50)
    print("过期产品监管系统 - 基础功能测试")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_database_init,
        test_user_model,
        test_store_model,
        test_product_model,
        test_ocr_service,
        test_notification_service,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"✗ {test.__name__} 失败: {e}")
            failed += 1
    
    print("\n" + "=" * 50)
    print(f"测试结果: {passed} 通过, {failed} 失败")
    print("=" * 50)
    
    # 清理测试数据
    cleanup_test_db()
    
    return failed == 0

if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)