import logging
from datetime import datetime, timedelta
from typing import List, Dict
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Product, User, Store, ReminderLog
from app.services.notification_service import notification_service

logger = logging.getLogger(__name__)

class SchedulerService:
    def __init__(self):
        self.scheduler = BackgroundScheduler()
        self.scheduler.start()
        self.setup_jobs()
    
    def setup_jobs(self):
        """设置定时任务"""
        # 每小时检查一次过期产品
        self.scheduler.add_job(
            func=self.check_expiring_products,
            trigger=CronTrigger(minute=0),  # 每小时的0分执行
            id='check_expiring_products',
            name='检查过期产品',
            replace_existing=True
        )
        
        # 每天上午9点发送汇总报告
        self.scheduler.add_job(
            func=self.send_daily_summary,
            trigger=CronTrigger(hour=9, minute=0),
            id='send_daily_summary',
            name='发送每日汇总',
            replace_existing=True
        )
        
        # 每天凌晨2点清理过期数据
        self.scheduler.add_job(
            func=self.cleanup_expired_data,
            trigger=CronTrigger(hour=2, minute=0),
            id='cleanup_expired_data',
            name='清理过期数据',
            replace_existing=True
        )
        
        logger.info("定时任务设置完成")
    
    def check_expiring_products(self):
        """检查即将过期的产品"""
        try:
            db = SessionLocal()
            current_time = datetime.now()
            
            # 查询即将过期的产品（未提醒的）
            expiring_products = db.query(Product).filter(
                Product.status == "active",
                Product.is_reminded == False,
                Product.reminder_date <= current_time
            ).all()
            
            logger.info(f"发现 {len(expiring_products)} 个即将过期的产品")
            
            for product in expiring_products:
                self.send_expiry_reminder(db, product)
            
            db.commit()
            
        except Exception as e:
            logger.error(f"检查过期产品时发生错误: {str(e)}")
            db.rollback()
        finally:
            db.close()
    
    def send_expiry_reminder(self, db: Session, product: Product):
        """发送过期提醒"""
        try:
            # 获取店铺信息
            store = db.query(Store).filter(Store.id == product.store_id).first()
            if not store:
                logger.warning(f"产品 {product.id} 的店铺信息不存在")
                return
            
            # 获取需要通知的用户（店铺经理和产品创建者）
            users_to_notify = []
            
            # 添加店铺经理
            if store.manager:
                users_to_notify.append(store.manager)
            
            # 添加产品创建者（如果不是同一人）
            if product.creator and product.creator.id != store.manager_id:
                users_to_notify.append(product.creator)
            
            # 添加所有相关的上级管理员
            for user in users_to_notify.copy():
                manager = user.manager
                while manager:
                    if manager not in users_to_notify:
                        users_to_notify.append(manager)
                    manager = manager.manager
            
            # 发送提醒
            for user in users_to_notify:
                user_info = {
                    "id": user.id,
                    "username": user.username,
                    "wechat_id": user.wechat_id,
                    "phone": user.phone
                }
                
                product_info = {
                    "id": product.id,
                    "name": product.name,
                    "product_code": product.product_code,
                    "category": product.category,
                    "production_date": product.production_date,
                    "expiry_date": product.expiry_date
                }
                
                store_info = {
                    "id": store.id,
                    "name": store.name,
                    "address": store.address
                }
                
                # 发送通知
                result = notification_service.send_expiry_reminder(user_info, product_info, store_info)
                
                # 记录提醒日志
                for reminder_type, success in result.items():
                    if reminder_type in ["wechat", "sms"] and success:
                        reminder_log = ReminderLog(
                            product_id=product.id,
                            reminder_type=reminder_type,
                            message=notification_service.build_expiry_message(product_info, store_info),
                            is_sent=True,
                            sent_at=datetime.now()
                        )
                        db.add(reminder_log)
            
            # 标记产品已提醒
            product.is_reminded = True
            db.commit()
            
        except Exception as e:
            logger.error(f"发送过期提醒时发生错误: {str(e)}")
            db.rollback()
    
    def send_daily_summary(self):
        """发送每日汇总"""
        try:
            db = SessionLocal()
            
            # 获取统计数据
            summary_data = self.get_daily_summary_data(db)
            
            # 获取所有经理级别以上的用户
            managers = db.query(User).filter(
                User.role.in_(["manager", "admin"]),
                User.is_active == True
            ).all()
            
            for manager in managers:
                # 只发送管理的店铺相关数据
                filtered_summary = self.filter_summary_by_manager(db, manager, summary_data)
                
                user_info = {
                    "id": manager.id,
                    "username": manager.username,
                    "wechat_id": manager.wechat_id,
                    "phone": manager.phone
                }
                
                notification_service.send_daily_summary(user_info, filtered_summary)
            
            db.close()
            
        except Exception as e:
            logger.error(f"发送每日汇总时发生错误: {str(e)}")
    
    def get_daily_summary_data(self, db: Session) -> Dict:
        """获取每日汇总数据"""
        current_date = datetime.now().date()
        
        # 总产品数
        total_products = db.query(Product).count()
        
        # 活跃产品数
        active_products = db.query(Product).filter(Product.status == "active").count()
        
        # 今日过期产品数
        expired_today = db.query(Product).filter(
            Product.expiry_date >= current_date,
            Product.expiry_date < current_date + timedelta(days=1)
        ).count()
        
        # 即将过期产品数（7天内）
        expiring_soon = db.query(Product).filter(
            Product.status == "active",
            Product.expiry_date >= current_date,
            Product.expiry_date <= current_date + timedelta(days=7)
        ).count()
        
        return {
            "total_products": total_products,
            "active_products": active_products,
            "expired_today": expired_today,
            "expiring_soon": expiring_soon
        }
    
    def filter_summary_by_manager(self, db: Session, manager: User, summary_data: Dict) -> Dict:
        """根据经理权限过滤汇总数据"""
        # 获取经理管理的店铺
        managed_stores = db.query(Store).filter(Store.manager_id == manager.id).all()
        store_ids = [store.id for store in managed_stores]
        
        if not store_ids:
            return summary_data
        
        current_date = datetime.now().date()
        
        # 重新计算该经理管理范围内的数据
        total_products = db.query(Product).filter(Product.store_id.in_(store_ids)).count()
        
        active_products = db.query(Product).filter(
            Product.store_id.in_(store_ids),
            Product.status == "active"
        ).count()
        
        expired_today = db.query(Product).filter(
            Product.store_id.in_(store_ids),
            Product.expiry_date >= current_date,
            Product.expiry_date < current_date + timedelta(days=1)
        ).count()
        
        expiring_soon = db.query(Product).filter(
            Product.store_id.in_(store_ids),
            Product.status == "active",
            Product.expiry_date >= current_date,
            Product.expiry_date <= current_date + timedelta(days=7)
        ).count()
        
        return {
            "total_products": total_products,
            "active_products": active_products,
            "expired_today": expired_today,
            "expiring_soon": expiring_soon
        }
    
    def cleanup_expired_data(self):
        """清理过期数据"""
        try:
            db = SessionLocal()
            
            # 清理30天前的提醒日志
            cutoff_date = datetime.now() - timedelta(days=30)
            old_logs = db.query(ReminderLog).filter(
                ReminderLog.created_at < cutoff_date
            ).delete()
            
            # 更新过期产品状态
            expired_products = db.query(Product).filter(
                Product.expiry_date < datetime.now(),
                Product.status == "active"
            ).update({"status": "expired"})
            
            db.commit()
            
            logger.info(f"清理了 {old_logs} 条提醒日志，更新了 {expired_products} 个过期产品状态")
            
        except Exception as e:
            logger.error(f"清理过期数据时发生错误: {str(e)}")
            db.rollback()
        finally:
            db.close()
    
    def stop(self):
        """停止调度器"""
        self.scheduler.shutdown()
        logger.info("任务调度器已停止")

# 创建全局调度服务实例
scheduler_service = SchedulerService()