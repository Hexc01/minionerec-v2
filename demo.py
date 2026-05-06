#!/usr/bin/env python3
"""
MiniOneRec Demo - 简化版生成式推荐系统演示
基于Qwen2.5-7B-Instruct模型，展示基本推荐流程
"""

import json
import torch
import numpy as np
from pathlib import Path
from typing import List, Dict, Any, Optional
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from peft import PeftModel

class MiniOneRecDemo:
    """MiniOneRec演示类"""

    def __init__(self, model_path: Optional[str] = None):
        """初始化演示类

        Args:
            model_path: 模型路径，如果为None则使用默认路径
        """
        self.model_path = model_path or "./models/qwen2.5-7b-gptq"
        self.model = None
        self.tokenizer = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        # 示例物品数据
        self.sample_items = self._load_sample_items()

    def _load_sample_items(self) -> List[Dict[str, Any]]:
        """加载示例物品数据"""
        # 这里使用一些示例物品数据
        # 实际应用中应该从文件加载
        return [
            {
                "id": "item_001",
                "title": "无线蓝牙耳机",
                "description": "高品质无线蓝牙耳机，主动降噪，长续航",
                "category": "电子产品",
                "price": 299.0
            },
            {
                "id": "item_002",
                "title": "机械键盘",
                "description": " Cherry MX红轴机械键盘，RGB背光",
                "category": "电脑外设",
                "price": 599.0
            },
            {
                "id": "item_003",
                "title": "智能手表",
                "description": "多功能智能手表，健康监测，运动追踪",
                "category": "智能穿戴",
                "price": 899.0
            },
            {
                "id": "item_004",
                "title": "便携式充电宝",
                "description": "20000mAh大容量充电宝，快充支持",
                "category": "移动电源",
                "price": 149.0
            },
            {
                "id": "item_005",
                "title": "降噪耳塞",
                "description": "入耳式降噪耳塞，通透模式，长续航",
                "category": "音频设备",
                "price": 399.0
            },
            {
                "id": "item_006",
                "title": "游戏鼠标",
                "description": "高精度游戏鼠标，可编程按键，RGB灯效",
                "category": "游戏外设",
                "price": 249.0
            },
            {
                "id": "item_007",
                "title": "移动硬盘",
                "description": "2TB便携式移动硬盘，USB3.0高速传输",
                "category": "存储设备",
                "price": 499.0
            },
            {
                "id": "item_008",
                "title": "无线充电器",
                "description": "15W无线快充充电器，兼容多种设备",
                "category": "充电设备",
                "price": 129.0
            }
        ]

    def load_model(self):
        """加载模型和分词器"""
        print("正在加载模型...")

        # 检查模型路径是否存在
        model_path = Path(self.model_path)
        if not model_path.exists():
            print(f"错误: 模型路径不存在: {model_path}")
            print("请先运行 download_model.py 下载模型")
            return False

        try:
            # 配置量化参数
            quantization_config = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_compute_dtype=torch.float16,
                bnb_4bit_quant_type="nf4",
                bnb_4bit_use_double_quant=True,
            )

            # 加载分词器
            print("加载分词器...")
            self.tokenizer = AutoTokenizer.from_pretrained(
                str(model_path),
                trust_remote_code=True,
                padding_side="right"
            )

            # 加载模型
            print("加载模型...")
            self.model = AutoModelForCausalLM.from_pretrained(
                str(model_path),
                quantization_config=quantization_config,
                device_map="auto",
                trust_remote_code=True,
                torch_dtype=torch.float16
            )

            print("模型加载完成!")
            return True

        except Exception as e:
            print(f"模型加载失败: {e}")
            print("\n可能的原因:")
            print("1. 模型文件不完整或损坏")
            print("2. GPU显存不足")
            print("3. 依赖库版本不兼容")
            return False

    def generate_recommendation_prompt(self, user_history: List[str], candidate_items: List[Dict]) -> str:
        """生成推荐提示词

        Args:
            user_history: 用户历史交互物品ID列表
            candidate_items: 候选物品列表

        Returns:
            格式化的提示词
        """
        # 获取历史物品信息
        history_items = []
        for item_id in user_history:
            for item in self.sample_items:
                if item["id"] == item_id:
                    history_items.append(item)
                    break

        # 构建提示词
        prompt = "你是一个智能推荐系统。根据用户的历史购买记录，为用户推荐最合适的商品。\n\n"
        prompt += "用户历史购买记录:\n"

        for i, item in enumerate(history_items[-5:], 1):  # 只显示最近5个
            prompt += f"{i}. {item['title']} - {item['description']} (类别: {item['category']}, 价格: ¥{item['price']})\n"

        prompt += "\n候选商品列表:\n"
        for i, item in enumerate(candidate_items, 1):
            prompt += f"{i}. {item['title']} - {item['description']} (类别: {item['category']}, 价格: ¥{item['price']})\n"

        prompt += "\n请根据用户的购买历史，从候选商品中选择3个最可能感兴趣的商品，并按推荐顺序排列。"
        prompt += "\n推荐理由要简短，突出商品与用户兴趣的相关性。"
        prompt += "\n输出格式:\n1. 商品名称 - 推荐理由\n2. 商品名称 - 推荐理由\n3. 商品名称 - 推荐理由"

        return prompt

    def get_recommendations(self, user_history: List[str], candidate_items: List[Dict], top_k: int = 3) -> List[Dict]:
        """获取推荐结果

        Args:
            user_history: 用户历史交互物品ID列表
            candidate_items: 候选物品列表
            top_k: 推荐数量

        Returns:
            推荐结果列表
        """
        if not self.model or not self.tokenizer:
            print("错误: 模型未加载")
            return []

        # 生成提示词
        prompt = self.generate_recommendation_prompt(user_history, candidate_items)

        # 编码输入
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)

        # 生成推荐
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                max_new_tokens=512,
                temperature=0.7,
                top_p=0.9,
                do_sample=True,
                pad_token_id=self.tokenizer.eos_token_id
            )

        # 解码输出
        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

        # 解析推荐结果
        recommendations = self._parse_recommendations(response, candidate_items, top_k)

        return recommendations

    def _parse_recommendations(self, response: str, candidate_items: List[Dict], top_k: int) -> List[Dict]:
        """解析模型输出的推荐结果

        Args:
            response: 模型输出文本
            candidate_items: 候选物品列表
            top_k: 推荐数量

        Returns:
            解析后的推荐结果
        """
        recommendations = []

        # 简单解析逻辑
        lines = response.split('\n')
        for line in lines:
            if line.strip() and line[0].isdigit():
                # 尝试解析推荐行
                parts = line.split('.', 1)
                if len(parts) > 1:
                    item_part = parts[1].strip()
                    if ' - ' in item_part:
                        item_name, reason = item_part.split(' - ', 1)
                        item_name = item_name.strip()
                        reason = reason.strip()

                        # 查找匹配的物品
                        for item in candidate_items:
                            if item["title"] in item_name or item_name in item["title"]:
                                recommendations.append({
                                    "item": item,
                                    "reason": reason,
                                    "confidence": 0.8  # 模拟置信度
                                })
                                break

        # 如果没有解析到足够的结果，返回前top_k个候选物品
        if len(recommendations) < top_k:
            for item in candidate_items[:top_k]:
                if not any(r["item"]["id"] == item["id"] for r in recommendations):
                    recommendations.append({
                        "item": item,
                        "reason": "基于用户兴趣的推荐",
                        "confidence": 0.6
                    })

        return recommendations[:top_k]

    def run_demo(self):
        """运行演示"""
        print("=" * 60)
        print("MiniOneRec Demo - 生成式推荐系统演示")
        print("=" * 60)

        # 加载模型
        if not self.load_model():
            return

        # 示例用户历史
        user_history = ["item_001", "item_002", "item_005"]  # 耳机、键盘、耳塞

        # 候选物品 (排除已购买的)
        candidate_items = [item for item in self.sample_items if item["id"] not in user_history]

        print(f"\n用户历史购买: {len(user_history)} 件商品")
        for item_id in user_history:
            for item in self.sample_items:
                if item["id"] == item_id:
                    print(f"  - {item['title']}")
                    break

        print(f"\n候选商品: {len(candidate_items)} 件")

        # 获取推荐
        print("\n正在生成推荐...")
        recommendations = self.get_recommendations(user_history, candidate_items, top_k=3)

        # 显示推荐结果
        print("\n" + "=" * 60)
        print("推荐结果:")
        print("=" * 60)

        for i, rec in enumerate(recommendations, 1):
            item = rec["item"]
            print(f"{i}. {item['title']}")
            print(f"   描述: {item['description']}")
            print(f"   类别: {item['category']}")
            print(f"   价格: ¥{item['price']}")
            print(f"   推荐理由: {rec['reason']}")
            print(f"   置信度: {rec['confidence']:.2f}")
            print()

        print("=" * 60)
        print("演示完成!")
        print("=" * 60)

def main():
    """主函数"""
    # 创建演示实例
    demo = MiniOneRecDemo()

    # 运行演示
    demo.run_demo()

if __name__ == "__main__":
    main()