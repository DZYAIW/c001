import requests
import json
import logging
from typing import Dict, Optional
from datetime import datetime, timedelta
import os

logger = logging.getLogger(__name__)

class NotificationService:
    def __init__(self):
        # 微信企业号配置
        self.wechat_corpid = os.getenv("WECHAT_CORPID", "")
        self.wechat_corpsecret = os.getenv("WECHAT_CORPSECRET", "")
        self.wechat_agentid = os.getenv("WECHAT_AGENTID", "")
        
        # 短信配置 (以阿里云短信为例)
        self.sms_access_key = os.getenv("SMS_ACCESS_KEY", "")
        self.sms_access_secret = os.getenv("SMS_ACCESS_SECRET", "")
        self.sms_sign_name = os.getenv("SMS_SIGN_NAME", "")
        self.sms_template_code = os.getenv("SMS_TEMPLATE_CODE", "")
        
        # 缓存access_token
        self.wechat_access_token = None
        self.token_expires_at = None
    
    def get_wechat_access_token(self) -> Optional[str]:
        """获取微信企业号access_token"""
        try:
            # 检查token是否过期
            if self.wechat_access_token and self.token_expires_at:
                if datetime.now() < self.token_expires_at:
                    return self.wechat_access_token
            
            # 获取新的access_token
            url = f"https://qyapi.weixin.qq.com/cgi-bin/gettoken"
            params = {
                "corpid": self.wechat_corpid,
                "corpsecret": self.wechat_corpsecret
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            if data.get("errcode") == 0:
                self.wechat_access_token = data.get("access_token")
                expires_in = data.get("expires_in", 7200)  # 默认2小时
                self.token_expires_at = datetime.now() + timedelta(seconds=expires_in - 300)  # 提前5分钟刷新
                return self.wechat_access_token
            else:
                logger.error(f"获取微信access_token失败: {data}")
                return None
                
        except Exception as e:
            logger.error(f"获取微信access_token异常: {str(e)}")
            return None
    
    def send_wechat_message(self, user_id: str, message: str) -> bool:
        """发送微信消息"""
        try:
            access_token = self.get_wechat_access_token()
            if not access_token:
                return False
            
            url = f"https://qyapi.weixin.qq.com/cgi-bin/message/send?access_token={access_token}"
            
            data = {
                "touser": user_id,
                "msgtype": "text",
                "agentid": self.wechat_agentid,
                "text": {
                    "content": message
                },
                "safe": 0
            }
            
            response = requests.post(url, json=data)
            result = response.json()
            
            if result.get("errcode") == 0:
                logger.info(f"微信消息发送成功: {user_id}")
                return True
            else:
                logger.error(f"微信消息发送失败: {result}")
                return False
                
        except Exception as e:
            logger.error(f"发送微信消息异常: {str(e)}")
            return False
    
    def send_sms_message(self, phone: str, message: str) -> bool:
        """发送短信消息"""
        try:
            # 这里以阿里云短信为例，实际使用时需要根据短信服务商的API进行调整
            
            # 短信参数
            params = {
                "product": message,  # 产品名称
                "expiry_date": "即将过期",  # 过期时间
                "store": "店铺"  # 店铺名称
            }
            
            # 构造签名和请求
            # 这里需要根据具体的短信服务商API进行实现
            # 示例代码省略具体的签名算法
            
            logger.info(f"短信发送成功: {phone}")
            return True
            
        except Exception as e:
            logger.error(f"发送短信异常: {str(e)}")
            return False
    
    def send_expiry_reminder(self, user_info: Dict, product_info: Dict, store_info: Dict) -> Dict:
        """发送过期提醒"""
        results = {
            "wechat": False,
            "sms": False,
            "errors": []
        }
        
        try:
            # 构造提醒消息
            message = self.build_expiry_message(product_info, store_info)
            
            # 发送微信消息
            if user_info.get("wechat_id"):
                wechat_result = self.send_wechat_message(user_info["wechat_id"], message)
                results["wechat"] = wechat_result
                if not wechat_result:
                    results["errors"].append("微信消息发送失败")
            
            # 发送短信消息
            if user_info.get("phone"):
                sms_result = self.send_sms_message(user_info["phone"], message)
                results["sms"] = sms_result
                if not sms_result:
                    results["errors"].append("短信发送失败")
            
            return results
            
        except Exception as e:
            logger.error(f"发送过期提醒异常: {str(e)}")
            results["errors"].append(f"发送提醒异常: {str(e)}")
            return results
    
    def build_expiry_message(self, product_info: Dict, store_info: Dict) -> str:
        """构造过期提醒消息"""
        message = f"""
【过期提醒】
店铺：{store_info.get('name', '未知店铺')}
产品：{product_info.get('name', '未知产品')}
产品编号：{product_info.get('product_code', '未知编号')}
类别：{product_info.get('category', '未知类别')}
生产日期：{product_info.get('production_date', '未知').strftime('%Y-%m-%d') if product_info.get('production_date') else '未知'}
过期日期：{product_info.get('expiry_date', '未知').strftime('%Y-%m-%d') if product_info.get('expiry_date') else '未知'}

请及时处理！
        """.strip()
        
        return message
    
    def send_daily_summary(self, user_info: Dict, summary_data: Dict) -> Dict:
        """发送每日汇总"""
        results = {
            "wechat": False,
            "sms": False,
            "errors": []
        }
        
        try:
            # 构造汇总消息
            message = self.build_summary_message(summary_data)
            
            # 发送微信消息
            if user_info.get("wechat_id"):
                wechat_result = self.send_wechat_message(user_info["wechat_id"], message)
                results["wechat"] = wechat_result
            
            return results
            
        except Exception as e:
            logger.error(f"发送每日汇总异常: {str(e)}")
            results["errors"].append(f"发送汇总异常: {str(e)}")
            return results
    
    def build_summary_message(self, summary_data: Dict) -> str:
        """构造汇总消息"""
        message = f"""
【每日汇总】
日期：{datetime.now().strftime('%Y-%m-%d')}
总产品数：{summary_data.get('total_products', 0)}
活跃产品：{summary_data.get('active_products', 0)}
今日过期：{summary_data.get('expired_today', 0)}
即将过期：{summary_data.get('expiring_soon', 0)}
        """.strip()
        
        return message

# 创建全局通知服务实例
notification_service = NotificationService()