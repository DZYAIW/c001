from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    full_name = Column(String)
    phone = Column(String)
    wechat_id = Column(String)
    role = Column(String, default="employee")  # admin, manager, employee
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 组织架构关系
    manager_id = Column(Integer, ForeignKey("users.id"))
    manager = relationship("User", remote_side=[id])
    
    # 用户管理的店铺
    managed_stores = relationship("Store", back_populates="manager")
    
    # 用户创建的产品
    products = relationship("Product", back_populates="creator")

class Store(Base):
    __tablename__ = "stores"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    address = Column(String)
    phone = Column(String)
    description = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 店铺经理
    manager_id = Column(Integer, ForeignKey("users.id"))
    manager = relationship("User", back_populates="managed_stores")
    
    # 店铺产品
    products = relationship("Product", back_populates="store")

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    product_code = Column(String, index=True)  # 产品编号
    category = Column(String)  # 产品类别：蛋糕坯子、巧克力、奶油等
    
    # 时间信息
    production_date = Column(DateTime)  # 出厂时间
    expiry_date = Column(DateTime)  # 到期时间
    reminder_date = Column(DateTime)  # 提醒时间
    
    # 图片信息
    image_path = Column(String)  # 产品图片路径
    label_image_path = Column(String)  # 标签图片路径
    
    # OCR识别结果
    ocr_text = Column(Text)  # OCR识别的文本
    ocr_confidence = Column(Float)  # OCR识别置信度
    
    # 状态
    status = Column(String, default="active")  # active, expired, consumed
    is_reminded = Column(Boolean, default=False)  # 是否已提醒
    
    # 关联信息
    store_id = Column(Integer, ForeignKey("stores.id"))
    store = relationship("Store", back_populates="products")
    
    creator_id = Column(Integer, ForeignKey("users.id"))
    creator = relationship("User", back_populates="products")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 提醒记录
    reminders = relationship("ReminderLog", back_populates="product")

class ReminderLog(Base):
    __tablename__ = "reminder_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    product = relationship("Product", back_populates="reminders")
    
    reminder_type = Column(String)  # wechat, sms, email
    message = Column(Text)
    is_sent = Column(Boolean, default=False)
    sent_at = Column(DateTime)
    error_message = Column(Text)
    
    created_at = Column(DateTime, default=datetime.utcnow)