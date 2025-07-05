from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# 用户相关模型
class UserBase(BaseModel):
    username: str
    email: EmailStr
    full_name: str
    phone: Optional[str] = None
    wechat_id: Optional[str] = None
    role: str = "employee"

class UserCreate(UserBase):
    password: str
    manager_id: Optional[int] = None

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    wechat_id: Optional[str] = None
    role: Optional[str] = None
    manager_id: Optional[int] = None

class User(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# 店铺相关模型
class StoreBase(BaseModel):
    name: str
    address: Optional[str] = None
    phone: Optional[str] = None
    description: Optional[str] = None

class StoreCreate(StoreBase):
    manager_id: int

class StoreUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    description: Optional[str] = None
    manager_id: Optional[int] = None

class Store(StoreBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    manager_id: int
    
    class Config:
        from_attributes = True

# 产品相关模型
class ProductBase(BaseModel):
    name: str
    product_code: str
    category: str
    production_date: datetime
    expiry_date: datetime
    reminder_date: Optional[datetime] = None

class ProductCreate(ProductBase):
    store_id: int

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    product_code: Optional[str] = None
    category: Optional[str] = None
    production_date: Optional[datetime] = None
    expiry_date: Optional[datetime] = None
    reminder_date: Optional[datetime] = None
    status: Optional[str] = None

class Product(ProductBase):
    id: int
    image_path: Optional[str] = None
    label_image_path: Optional[str] = None
    ocr_text: Optional[str] = None
    ocr_confidence: Optional[float] = None
    status: str
    is_reminded: bool
    store_id: int
    creator_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# OCR识别结果模型
class OCRResult(BaseModel):
    text: str
    confidence: float
    detected_dates: List[str]
    production_date: Optional[datetime] = None
    expiry_date: Optional[datetime] = None

# 提醒日志模型
class ReminderLogBase(BaseModel):
    reminder_type: str
    message: str

class ReminderLog(ReminderLogBase):
    id: int
    product_id: int
    is_sent: bool
    sent_at: Optional[datetime] = None
    error_message: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# 认证相关模型
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

# 统计相关模型
class DashboardStats(BaseModel):
    total_products: int
    active_products: int
    expired_products: int
    expiring_soon: int
    total_stores: int
    total_users: int