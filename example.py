#!/usr/bin/env python3
"""
MiniOneRec Demo - 使用示例
展示如何在自己的项目中使用MiniOneRec进行推荐
"""

import json
from pathlib import Path
from typing import List, Dict, Any, Optional

def create_custom_items():
    """创建自定义物品数据"""
    return [
        {
            "id": "book_001",
            "title": "Python编程从入门到实践",
            "description": "Python编程经典教程，适合初学者",
            "category": "编程书籍",
            "price": 89.0
        },
        {
            "id": "book_002",
            "title": "深度学习入门",
            "description": "深度学习基础理论与实践",
            "category": "人工智能",
            "price": 128.0
        },
        {
            "id": "book_003",
            "title": "数据结构与算法分析",
            "description": "计算机科学核心课程教材",
            "category": "计算机科学",
            "price": 65.0
        },
        {
            "id": "course_001",
            "title": "机器学习实战课程",
            "description": "从零开始学习机器学习算法",
            "category": "在线课程",
            "price": 299.0
        },
        {
            "id": "course_002",
            "title": "Web开发全栈课程",
            "description": "前后端开发完整教程",
            "category": "在线课程",
            "price": 399.0
        },
        {
            "id": "tool_001",
            "title": "Jupyter Notebook",
            "description": "交互式编程环境，适合数据分析",
            "category": "开发工具",
            "price": 0.0
        },
        {
            "id": "tool_002",
            "title": "PyCharm专业版",
            "description": "Python IDE，智能代码补全",
            "category": "开发工具",
            "price": 199.0
        }
    ]

def create_custom_user_history():
    """创建自定义用户历史"""
    return ["book_001", "course_001", "tool_001"]  # Python书、机器学习课程、Jupyter

def simulate_recommendation(user_history: List[str], candidate_items: List[Dict], top_k: int = 3):
    """模拟推荐过程（不使用真实模型）"""
    print("模拟推荐过程...")
    print(f"用户历史: {len(user_history)} 个物品")
    print(f"候选物品: {len(candidate_items)} 个")

    # 简单的基于规则的推荐
    recommendations = []

    # 分析用户兴趣
    user_categories = set()
    for item_id in user_history:
        for item in create_custom_items():
            if item["id"] == item_id:
                user_categories.add(item["category"])
                break

    print(f"用户兴趣类别: {user_categories}")

    # 基于类别相似度推荐
    for item in candidate_items:
        if item["category"] in user_categories:
            recommendations.append({
                "item": item,
                "reason": f"与用户兴趣类别 '{item['category']}' 匹配",
                "confidence": 0.9
            })
        elif "编程" in item["title"] or "开发" in item["title"]:
            recommendations.append({
                "item": item,
                "reason": "与用户学习编程的兴趣相关",
                "confidence": 0.7
            })

    # 如果推荐不足，添加其他物品
    if len(recommendations) < top_k:
        for item in candidate_items:
            if not any(r["item"]["id"] == item["id"] for r in recommendations):
                recommendations.append({
                    "item": item,
                    "reason": "基于流行度的推荐",
                    "confidence": 0.5
                })
                if len(recommendations) >= top_k:
                    break

    return recommendations[:top_k]

def display_recommendations(recommendations: List[Dict]):
    """显示推荐结果"""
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

def save_recommendations_to_file(recommendations: List[Dict], filename: str = "recommendations.json"):
    """保存推荐结果到文件"""
    output_data = {
        "timestamp": "2026-05-06",
        "recommendations": []
    }

    for rec in recommendations:
        item = rec["item"]
        output_data["recommendations"].append({
            "item_id": item["id"],
            "title": item["title"],
            "description": item["description"],
            "category": item["category"],
            "price": item["price"],
            "reason": rec["reason"],
            "confidence": rec["confidence"]
        })

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)

    print(f"推荐结果已保存到: {filename}")

def main():
    """主函数"""
    print("=" * 60)
    print("MiniOneRec Demo - 使用示例")
    print("=" * 60)

    # 创建自定义数据
    custom_items = create_custom_items()
    user_history = create_custom_user_history()

    # 候选物品（排除用户已购买的）
    candidate_items = [item for item in custom_items if item["id"] not in user_history]

    print(f"用户历史购买: {len(user_history)} 个物品")
    for item_id in user_history:
        for item in custom_items:
            if item["id"] == item_id:
                print(f"  - {item['title']} ({item['category']})")
                break

    print(f"\n候选物品: {len(candidate_items)} 个")

    # 模拟推荐
    recommendations = simulate_recommendation(user_history, candidate_items, top_k=3)

    # 显示推荐结果
    display_recommendations(recommendations)

    # 保存推荐结果
    save_recommendations_to_file(recommendations)

    print("\n" + "=" * 60)
    print("示例完成!")
    print("=" * 60)

    print("\n提示:")
    print("1. 要使用真实模型，请先运行 download_model.py 下载模型")
    print("2. 然后运行 python demo.py 使用完整功能")
    print("3. 可以修改 create_custom_items() 函数添加自己的物品数据")
    print("4. 可以修改 create_custom_user_history() 函数模拟不同用户")

if __name__ == "__main__":
    main()