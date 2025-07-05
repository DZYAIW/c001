import re
from typing import List, Optional, Tuple
from datetime import datetime
import logging
from PIL import Image
import io

logger = logging.getLogger(__name__)

class OCRService:
    def __init__(self):
        self.date_patterns = [
            r'(\d{4})[年\-/](\d{1,2})[月\-/](\d{1,2})[日\s]?',  # 2023年12月25日
            r'(\d{4})[年\-/](\d{1,2})[月\-/](\d{1,2})',  # 2023-12-25
            r'(\d{1,2})[月\-/](\d{1,2})[日\s]?',  # 12月25日
            r'(\d{1,2})[/\-](\d{1,2})[/\-](\d{4})',  # 12/25/2023
            r'(\d{1,2})[/\-](\d{1,2})[/\-](\d{2})',  # 12/25/23
            r'(\d{2})(\d{2})(\d{2})',  # 231225
            r'(\d{4})(\d{2})(\d{2})',  # 20231225
        ]
        
        # 时间相关关键词
        self.time_keywords = [
            '生产日期', '出厂日期', '制造日期', '生产时间',
            '到期日期', '保质期', '有效期', '过期日期',
            '最佳食用期', '最佳赏味期'
        ]
        
        try:
            from paddleocr import PaddleOCR
            self.ocr = PaddleOCR(use_angle_cls=True, lang='ch')
        except ImportError:
            logger.warning("PaddleOCR not installed, OCR functionality will be limited")
            self.ocr = None
    
    def extract_text_from_image(self, image_path: str) -> Tuple[str, float]:
        """从图片中提取文本"""
        try:
            if self.ocr is None:
                return "OCR服务未可用", 0.0
            
            result = self.ocr.ocr(image_path, cls=True)
            
            text_lines = []
            confidences = []
            
            for line in result:
                for word_info in line:
                    text = word_info[1][0]
                    confidence = word_info[1][1]
                    text_lines.append(text)
                    confidences.append(confidence)
            
            full_text = ' '.join(text_lines)
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0.0
            
            return full_text, avg_confidence
            
        except Exception as e:
            logger.error(f"OCR处理失败: {str(e)}")
            return f"OCR处理失败: {str(e)}", 0.0
    
    def extract_dates_from_text(self, text: str) -> List[str]:
        """从文本中提取日期"""
        dates = []
        
        for pattern in self.date_patterns:
            matches = re.findall(pattern, text)
            for match in matches:
                dates.append(''.join(match))
        
        return dates
    
    def parse_date_string(self, date_str: str) -> Optional[datetime]:
        """解析日期字符串"""
        date_formats = [
            '%Y年%m月%d日',
            '%Y-%m-%d',
            '%Y/%m/%d',
            '%m/%d/%Y',
            '%m-%d-%Y',
            '%y%m%d',
            '%Y%m%d',
            '%m月%d日',
        ]
        
        for fmt in date_formats:
            try:
                return datetime.strptime(date_str, fmt)
            except ValueError:
                continue
        
        # 尝试智能解析
        try:
            # 处理年月日格式
            if '年' in date_str and '月' in date_str:
                # 2023年12月25日
                date_str = date_str.replace('年', '-').replace('月', '-').replace('日', '')
                return datetime.strptime(date_str, '%Y-%m-%d')
            
            # 处理纯数字格式
            if date_str.isdigit():
                if len(date_str) == 6:  # YYMMDD
                    year = int(date_str[:2])
                    if year > 50:  # 假设大于50的是19xx年
                        year += 1900
                    else:
                        year += 2000
                    month = int(date_str[2:4])
                    day = int(date_str[4:6])
                    return datetime(year, month, day)
                elif len(date_str) == 8:  # YYYYMMDD
                    year = int(date_str[:4])
                    month = int(date_str[4:6])
                    day = int(date_str[6:8])
                    return datetime(year, month, day)
        except ValueError:
            pass
        
        return None
    
    def identify_date_type(self, text: str, date_str: str) -> str:
        """识别日期类型（生产日期或过期日期）"""
        # 查找日期前后的关键词
        date_index = text.find(date_str)
        if date_index == -1:
            return "unknown"
        
        # 检查日期前后的文本
        before_text = text[:date_index].lower()
        after_text = text[date_index + len(date_str):].lower()
        
        # 生产日期相关关键词
        production_keywords = ['生产', '出厂', '制造', '生产日期', '出厂日期']
        # 过期日期相关关键词
        expiry_keywords = ['到期', '保质期', '有效期', '过期', '最佳食用期']
        
        for keyword in production_keywords:
            if keyword in before_text or keyword in after_text:
                return "production"
        
        for keyword in expiry_keywords:
            if keyword in before_text or keyword in after_text:
                return "expiry"
        
        return "unknown"
    
    def process_image(self, image_path: str) -> dict:
        """处理图片并返回OCR结果"""
        try:
            # 提取文本
            text, confidence = self.extract_text_from_image(image_path)
            
            # 提取日期
            date_strings = self.extract_dates_from_text(text)
            
            # 解析日期
            dates = []
            production_date = None
            expiry_date = None
            
            for date_str in date_strings:
                parsed_date = self.parse_date_string(date_str)
                if parsed_date:
                    date_type = self.identify_date_type(text, date_str)
                    dates.append({
                        'date_string': date_str,
                        'parsed_date': parsed_date,
                        'type': date_type
                    })
                    
                    if date_type == "production":
                        production_date = parsed_date
                    elif date_type == "expiry":
                        expiry_date = parsed_date
            
            # 如果没有明确识别出类型，尝试智能判断
            if not production_date and not expiry_date and dates:
                # 如果只有一个日期，假设是生产日期
                if len(dates) == 1:
                    production_date = dates[0]['parsed_date']
                # 如果有两个日期，较早的是生产日期，较晚的是过期日期
                elif len(dates) == 2:
                    sorted_dates = sorted(dates, key=lambda x: x['parsed_date'])
                    production_date = sorted_dates[0]['parsed_date']
                    expiry_date = sorted_dates[1]['parsed_date']
            
            return {
                'text': text,
                'confidence': confidence,
                'detected_dates': date_strings,
                'production_date': production_date,
                'expiry_date': expiry_date,
                'success': True,
                'error': None
            }
            
        except Exception as e:
            logger.error(f"图片处理失败: {str(e)}")
            return {
                'text': '',
                'confidence': 0.0,
                'detected_dates': [],
                'production_date': None,
                'expiry_date': None,
                'success': False,
                'error': str(e)
            }

# 创建全局OCR服务实例
ocr_service = OCRService()