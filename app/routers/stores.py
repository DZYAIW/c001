from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Store, User
from app.schemas import Store as StoreSchema, StoreCreate, StoreUpdate
from app.routers.auth import get_current_active_user

router = APIRouter(prefix="/stores", tags=["stores"])

@router.get("/", response_model=List[StoreSchema])
async def get_stores(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """获取店铺列表"""
    query = db.query(Store).filter(Store.is_active == True)
    
    # 根据用户角色过滤
    if current_user.role == "manager":
        # 经理只能看到自己管理的店铺
        query = query.filter(Store.manager_id == current_user.id)
    elif current_user.role == "employee":
        # 员工只能看到自己所属店铺
        # 通过产品创建记录找到相关店铺
        from app.models import Product
        store_ids = db.query(Product.store_id).filter(
            Product.creator_id == current_user.id
        ).distinct().all()
        store_ids = [sid[0] for sid in store_ids]
        query = query.filter(Store.id.in_(store_ids))
    
    return query.offset(skip).limit(limit).all()

@router.post("/", response_model=StoreSchema)
async def create_store(
    store: StoreCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """创建店铺"""
    # 只有管理员可以创建店铺
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can create stores"
        )
    
    # 检查经理是否存在
    manager = db.query(User).filter(User.id == store.manager_id).first()
    if not manager:
        raise HTTPException(status_code=404, detail="Manager not found")
    
    # 创建店铺
    db_store = Store(
        name=store.name,
        address=store.address,
        phone=store.phone,
        description=store.description,
        manager_id=store.manager_id
    )
    
    db.add(db_store)
    db.commit()
    db.refresh(db_store)
    
    return db_store

@router.get("/{store_id}", response_model=StoreSchema)
async def get_store(
    store_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """获取店铺详情"""
    store = db.query(Store).filter(Store.id == store_id).first()
    if not store:
        raise HTTPException(status_code=404, detail="Store not found")
    
    # 检查权限
    if current_user.role == "manager" and store.manager_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You don't have permission to view this store"
        )
    
    return store

@router.put("/{store_id}", response_model=StoreSchema)
async def update_store(
    store_id: int,
    store_update: StoreUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """更新店铺"""
    store = db.query(Store).filter(Store.id == store_id).first()
    if not store:
        raise HTTPException(status_code=404, detail="Store not found")
    
    # 检查权限
    if current_user.role == "manager" and store.manager_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You don't have permission to update this store"
        )
    elif current_user.role == "employee":
        raise HTTPException(
            status_code=403,
            detail="Employees cannot update stores"
        )
    
    # 更新字段
    for field, value in store_update.dict(exclude_unset=True).items():
        setattr(store, field, value)
    
    db.commit()
    db.refresh(store)
    
    return store

@router.delete("/{store_id}")
async def delete_store(
    store_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """删除店铺"""
    # 只有管理员可以删除店铺
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can delete stores"
        )
    
    store = db.query(Store).filter(Store.id == store_id).first()
    if not store:
        raise HTTPException(status_code=404, detail="Store not found")
    
    # 检查是否有关联的产品
    from app.models import Product
    product_count = db.query(Product).filter(Product.store_id == store_id).count()
    if product_count > 0:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot delete store with {product_count} products"
        )
    
    db.delete(store)
    db.commit()
    
    return {"message": "Store deleted successfully"}

@router.get("/{store_id}/products")
async def get_store_products(
    store_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """获取店铺的产品列表"""
    store = db.query(Store).filter(Store.id == store_id).first()
    if not store:
        raise HTTPException(status_code=404, detail="Store not found")
    
    # 检查权限
    if current_user.role == "manager" and store.manager_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You don't have permission to view this store's products"
        )
    
    from app.models import Product
    products = db.query(Product).filter(Product.store_id == store_id).all()
    
    return products

@router.get("/{store_id}/stats")
async def get_store_stats(
    store_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """获取店铺统计信息"""
    store = db.query(Store).filter(Store.id == store_id).first()
    if not store:
        raise HTTPException(status_code=404, detail="Store not found")
    
    # 检查权限
    if current_user.role == "manager" and store.manager_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You don't have permission to view this store's stats"
        )
    
    from app.models import Product
    from datetime import datetime, timedelta
    
    current_date = datetime.now().date()
    
    # 统计数据
    total_products = db.query(Product).filter(Product.store_id == store_id).count()
    active_products = db.query(Product).filter(
        Product.store_id == store_id,
        Product.status == "active"
    ).count()
    
    # 即将过期的产品（7天内）
    expiring_soon = db.query(Product).filter(
        Product.store_id == store_id,
        Product.status == "active",
        Product.expiry_date >= current_date,
        Product.expiry_date <= current_date + timedelta(days=7)
    ).count()
    
    expired_products = db.query(Product).filter(
        Product.store_id == store_id,
        Product.status == "expired"
    ).count()
    
    return {
        "store_id": store_id,
        "store_name": store.name,
        "total_products": total_products,
        "active_products": active_products,
        "expiring_soon": expiring_soon,
        "expired_products": expired_products
    }