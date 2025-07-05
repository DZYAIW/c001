import os
import uuid
from datetime import datetime, timedelta
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from PIL import Image
import shutil

from app.database import get_db
from app.models import Product, Store, User
from app.schemas import Product as ProductSchema, ProductCreate, ProductUpdate, OCRResult
from app.routers.auth import get_current_active_user
from app.services.ocr_service import ocr_service

router = APIRouter(prefix="/products", tags=["products"])

# 图片上传目录
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def save_uploaded_file(file: UploadFile, prefix: str = "product") -> str:
    """保存上传的文件"""
    file_extension = os.path.splitext(file.filename)[1]
    filename = f"{prefix}_{uuid.uuid4()}{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    return file_path

def validate_image(file: UploadFile) -> bool:
    """验证图片文件"""
    allowed_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif']
    file_extension = os.path.splitext(file.filename)[1].lower()
    
    if file_extension not in allowed_extensions:
        return False
    
    # 检查文件大小（最大10MB）
    if file.size > 10 * 1024 * 1024:
        return False
    
    return True

@router.post("/upload-image", response_model=OCRResult)
async def upload_and_ocr_image(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_active_user)
):
    """上传图片并进行OCR识别"""
    # 验证图片
    if not validate_image(file):
        raise HTTPException(
            status_code=400,
            detail="Invalid image file. Supported formats: JPG, JPEG, PNG, BMP, GIF. Max size: 10MB"
        )
    
    # 保存文件
    file_path = save_uploaded_file(file, "temp")
    
    try:
        # 进行OCR识别
        ocr_result = ocr_service.process_image(file_path)
        
        if not ocr_result["success"]:
            raise HTTPException(
                status_code=500,
                detail=f"OCR processing failed: {ocr_result['error']}"
            )
        
        return OCRResult(
            text=ocr_result["text"],
            confidence=ocr_result["confidence"],
            detected_dates=ocr_result["detected_dates"],
            production_date=ocr_result["production_date"],
            expiry_date=ocr_result["expiry_date"]
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Image processing failed: {str(e)}"
        )
    
    finally:
        # 清理临时文件
        try:
            os.remove(file_path)
        except:
            pass

@router.post("/", response_model=ProductSchema)
async def create_product(
    name: str = Form(...),
    product_code: str = Form(...),
    category: str = Form(...),
    store_id: int = Form(...),
    production_date: datetime = Form(...),
    expiry_date: datetime = Form(...),
    reminder_date: Optional[datetime] = Form(None),
    product_image: UploadFile = File(...),
    label_image: Optional[UploadFile] = File(None),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """创建产品"""
    # 验证店铺权限
    store = db.query(Store).filter(Store.id == store_id).first()
    if not store:
        raise HTTPException(status_code=404, detail="Store not found")
    
    # 检查用户是否有权限在此店铺添加产品
    if current_user.role == "employee" and store.manager_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You don't have permission to add products to this store"
        )
    
    # 验证图片
    if not validate_image(product_image):
        raise HTTPException(
            status_code=400,
            detail="Invalid product image"
        )
    
    if label_image and not validate_image(label_image):
        raise HTTPException(
            status_code=400,
            detail="Invalid label image"
        )
    
    # 保存图片
    product_image_path = save_uploaded_file(product_image, "product")
    label_image_path = None
    
    if label_image:
        label_image_path = save_uploaded_file(label_image, "label")
    
    try:
        # 如果没有设置提醒时间，默认为过期前1天
        if not reminder_date:
            reminder_date = expiry_date - timedelta(days=1)
        
        # 创建产品
        db_product = Product(
            name=name,
            product_code=product_code,
            category=category,
            store_id=store_id,
            creator_id=current_user.id,
            production_date=production_date,
            expiry_date=expiry_date,
            reminder_date=reminder_date,
            image_path=product_image_path,
            label_image_path=label_image_path
        )
        
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        
        return db_product
    
    except Exception as e:
        # 清理上传的文件
        try:
            os.remove(product_image_path)
            if label_image_path:
                os.remove(label_image_path)
        except:
            pass
        
        raise HTTPException(
            status_code=500,
            detail=f"Failed to create product: {str(e)}"
        )

@router.get("/", response_model=List[ProductSchema])
async def get_products(
    skip: int = 0,
    limit: int = 100,
    store_id: Optional[int] = None,
    status: Optional[str] = None,
    category: Optional[str] = None,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """获取产品列表"""
    query = db.query(Product)
    
    # 根据用户角色过滤
    if current_user.role == "employee":
        # 员工只能看到自己创建的产品
        query = query.filter(Product.creator_id == current_user.id)
    elif current_user.role == "manager":
        # 经理可以看到管理店铺的产品
        managed_store_ids = [store.id for store in current_user.managed_stores]
        query = query.filter(Product.store_id.in_(managed_store_ids))
    
    # 应用过滤条件
    if store_id:
        query = query.filter(Product.store_id == store_id)
    if status:
        query = query.filter(Product.status == status)
    if category:
        query = query.filter(Product.category == category)
    
    return query.offset(skip).limit(limit).all()

@router.get("/{product_id}", response_model=ProductSchema)
async def get_product(
    product_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """获取产品详情"""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # 检查权限
    if current_user.role == "employee" and product.creator_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You don't have permission to view this product"
        )
    
    return product

@router.put("/{product_id}", response_model=ProductSchema)
async def update_product(
    product_id: int,
    product_update: ProductUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """更新产品"""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # 检查权限
    if current_user.role == "employee" and product.creator_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You don't have permission to update this product"
        )
    
    # 更新字段
    for field, value in product_update.dict(exclude_unset=True).items():
        setattr(product, field, value)
    
    product.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(product)
    
    return product

@router.delete("/{product_id}")
async def delete_product(
    product_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """删除产品"""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # 检查权限
    if current_user.role == "employee" and product.creator_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You don't have permission to delete this product"
        )
    
    # 删除关联的图片文件
    try:
        if product.image_path and os.path.exists(product.image_path):
            os.remove(product.image_path)
        if product.label_image_path and os.path.exists(product.label_image_path):
            os.remove(product.label_image_path)
    except:
        pass
    
    db.delete(product)
    db.commit()
    
    return {"message": "Product deleted successfully"}

@router.get("/{product_id}/image")
async def get_product_image(
    product_id: int,
    image_type: str = "product",  # product or label
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """获取产品图片"""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # 检查权限
    if current_user.role == "employee" and product.creator_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You don't have permission to view this product"
        )
    
    if image_type == "product":
        image_path = product.image_path
    elif image_type == "label":
        image_path = product.label_image_path
    else:
        raise HTTPException(status_code=400, detail="Invalid image type")
    
    if not image_path or not os.path.exists(image_path):
        raise HTTPException(status_code=404, detail="Image not found")
    
    return FileResponse(image_path)

@router.get("/expiring/list", response_model=List[ProductSchema])
async def get_expiring_products(
    days: int = 7,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """获取即将过期的产品列表"""
    end_date = datetime.now() + timedelta(days=days)
    
    query = db.query(Product).filter(
        Product.status == "active",
        Product.expiry_date <= end_date,
        Product.expiry_date >= datetime.now()
    )
    
    # 根据用户角色过滤
    if current_user.role == "employee":
        query = query.filter(Product.creator_id == current_user.id)
    elif current_user.role == "manager":
        managed_store_ids = [store.id for store in current_user.managed_stores]
        query = query.filter(Product.store_id.in_(managed_store_ids))
    
    return query.all()

@router.post("/{product_id}/consume")
async def consume_product(
    product_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """标记产品为已消费"""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # 检查权限
    if current_user.role == "employee" and product.creator_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You don't have permission to update this product"
        )
    
    product.status = "consumed"
    product.updated_at = datetime.utcnow()
    db.commit()
    
    return {"message": "Product marked as consumed"}