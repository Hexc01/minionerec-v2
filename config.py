#!/usr/bin/env python3
"""
配置文件
包含模型路径、数据路径等配置
"""

import os
from pathlib import Path

# 项目根目录
PROJECT_ROOT = Path(__file__).parent

# 模型配置
MODEL_CONFIG = {
    # 量化版7B模型路径
    "model_path": PROJECT_ROOT / "models" / "qwen2.5-7b-gptq",

    # 模型参数
    "max_length": 512,
    "temperature": 0.7,
    "top_p": 0.9,
    "top_k": 50,
    "do_sample": True,

    # 量化配置
    "load_in_4bit": True,
    "bnb_4bit_compute_dtype": "float16",
    "bnb_4bit_quant_type": "nf4",
}

# 数据配置
DATA_CONFIG = {
    # 数据目录
    "data_dir": PROJECT_ROOT / "data",

    # 示例数据文件
    "sample_data": PROJECT_ROOT / "data" / "sample_items.json",

    # 最大历史记录长度
    "max_history_length": 10,

    # 推荐数量
    "top_k_recommendations": 5,
}

# 训练配置 (简化版)
TRAIN_CONFIG = {
    # 训练参数
    "batch_size": 4,
    "learning_rate": 2e-5,
    "num_epochs": 3,
    "warmup_steps": 100,
    "weight_decay": 0.01,

    # 输出目录
    "output_dir": PROJECT_ROOT / "output",

    # 日志目录
    "log_dir": PROJECT_ROOT / "logs",
}

# 评估配置
EVAL_CONFIG = {
    # 评估指标
    "metrics": ["hr@5", "ndcg@5", "hr@10", "ndcg@10"],

    # 评估批次大小
    "eval_batch_size": 8,
}

# 确保目录存在
def ensure_directories():
    """确保所有必要的目录存在"""
    directories = [
        MODEL_CONFIG["model_path"],
        DATA_CONFIG["data_dir"],
        TRAIN_CONFIG["output_dir"],
        TRAIN_CONFIG["log_dir"],
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)

# 检查模型是否存在
def check_model_exists():
    """检查模型是否已下载"""
    model_path = MODEL_CONFIG["model_path"]
    if not model_path.exists():
        return False

    # 检查是否有模型文件
    model_files = list(model_path.glob("*.safetensors")) + list(model_path.glob("*.bin"))
    return len(model_files) > 0

# 获取设备信息
def get_device():
    """获取计算设备"""
    import torch

    if torch.cuda.is_available():
        device = "cuda"
        gpu_name = torch.cuda.get_device_name(0)
        gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1024**3
        print(f"使用GPU: {gpu_name} ({gpu_memory:.1f}GB)")
    else:
        device = "cpu"
        print("警告: 未检测到GPU，将使用CPU运行（速度较慢）")

    return device

# 打印配置信息
def print_config():
    """打印当前配置"""
    print("=" * 50)
    print("MiniOneRec Demo 配置信息")
    print("=" * 50)

    print(f"项目根目录: {PROJECT_ROOT}")
    print(f"模型路径: {MODEL_CONFIG['model_path']}")
    print(f"数据目录: {DATA_CONFIG['data_dir']}")
    print(f"输出目录: {TRAIN_CONFIG['output_dir']}")

    print("\n模型配置:")
    print(f"  最大长度: {MODEL_CONFIG['max_length']}")
    print(f"  温度参数: {MODEL_CONFIG['temperature']}")
    print(f"  量化方式: {'4-bit' if MODEL_CONFIG['load_in_4bit'] else '8-bit'}")

    print("\n数据配置:")
    print(f"  最大历史长度: {DATA_CONFIG['max_history_length']}")
    print(f"  推荐数量: {DATA_CONFIG['top_k_recommendations']}")

    print("=" * 50)

if __name__ == "__main__":
    ensure_directories()
    print_config()