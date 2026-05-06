#!/bin/bash

# MiniOneRec Demo 环境设置脚本

set -e

echo "=========================================="
echo "MiniOneRec Demo - 环境设置"
echo "=========================================="

# 检查Python版本
echo "检查Python版本..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python版本: $python_version"

# 检查是否安装了conda
if command -v conda &> /dev/null; then
    echo "检测到conda环境"

    # 询问是否创建新环境
    read -p "是否创建新的conda环境 (推荐)? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "创建conda环境: minionerec"
        conda create -n minionerec python=3.11 -y

        echo "激活环境..."
        eval "$(conda shell.bash hook)"
        conda activate minionerec

        echo "环境已激活: $CONDA_DEFAULT_ENV"
    fi
else
    echo "未检测到conda，将使用系统Python"
    echo "建议安装conda以获得更好的环境管理"
fi

# 升级pip
echo "升级pip..."
pip install --upgrade pip

# 安装PyTorch (根据系统选择版本)
echo "安装PyTorch..."
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    # Linux系统
    if command -v nvidia-smi &> /dev/null; then
        echo "检测到NVIDIA GPU，安装CUDA版本..."
        pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
    else
        echo "未检测到NVIDIA GPU，安装CPU版本..."
        pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
    fi
elif [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS系统
    echo "安装macOS版本..."
    pip install torch torchvision torchaudio
else
    # 其他系统
    echo "安装默认版本..."
    pip install torch torchvision torchaudio
fi

# 安装其他依赖
echo "安装其他依赖..."
pip install -r requirements.txt

# 验证安装
echo ""
echo "验证安装..."
python3 -c "import torch; print(f'PyTorch版本: {torch.__version__}')"
python3 -c "import transformers; print(f'Transformers版本: {transformers.__version__}')"

# 检查GPU
echo ""
echo "检查GPU..."
python3 -c "
import torch
if torch.cuda.is_available():
    print(f'GPU可用: {torch.cuda.get_device_name(0)}')
    print(f'显存: {torch.cuda.get_device_properties(0).total_mem / 1024**3:.1f}GB')
else:
    print('警告: 未检测到GPU')
"

echo ""
echo "=========================================="
echo "环境设置完成!"
echo ""
echo "下一步:"
echo "1. 下载模型: python download_model.py"
echo "2. 运行演示: python demo.py"
echo "=========================================="