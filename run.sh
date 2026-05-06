#!/bin/bash

# MiniOneRec Demo 运行脚本

set -e

echo "=========================================="
echo "MiniOneRec Demo - 生成式推荐系统演示"
echo "=========================================="

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python3，请先安装Python"
    exit 1
fi

# 检查conda环境
if command -v conda &> /dev/null; then
    echo "检测到conda环境"
    read -p "是否创建新的conda环境? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "创建conda环境: minionerec"
        conda create -n minionerec python=3.11 -y
        echo "激活环境..."
        source activate minionerec
    fi
fi

# 安装依赖
echo "安装Python依赖..."
pip install -r requirements.txt

# 检查模型是否已下载
MODEL_DIR="./models/qwen2.5-7b-gptq"
if [ ! -d "$MODEL_DIR" ] || [ ! "$(ls -A $MODEL_DIR 2>/dev/null)" ]; then
    echo "模型未下载，开始下载..."
    python download_model.py
else
    echo "模型已存在: $MODEL_DIR"
fi

# 运行演示
echo ""
echo "开始运行演示..."
echo "=========================================="
python demo.py

echo ""
echo "=========================================="
echo "演示完成!"
echo "=========================================="