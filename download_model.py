#!/usr/bin/env python3
"""
下载量化版7B模型
支持从Hugging Face下载Qwen2.5-7B-Instruct的GPTQ量化版本
"""

import os
import sys
from pathlib import Path

def download_model():
    """下载量化版7B模型"""
    try:
        from huggingface_hub import snapshot_download
        from huggingface_hub import login

        # 模型ID (GPTQ量化版，约4GB)
        model_id = "Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4"

        # 本地保存路径
        local_dir = Path("./models/qwen2.5-7b-gptq")
        local_dir.mkdir(parents=True, exist_ok=True)

        print(f"正在下载模型: {model_id}")
        print(f"保存到: {local_dir.absolute()}")
        print("注意: 模型约4GB，下载需要一定时间...")

        # 下载模型
        snapshot_download(
            repo_id=model_id,
            local_dir=str(local_dir),
            local_dir_use_symlinks=False,
            resume_download=True
        )

        print(f"\n模型下载完成！")
        print(f"模型路径: {local_dir.absolute()}")

        # 检查下载是否成功
        if any(local_dir.glob("*.safetensors")):
            print("✓ 模型文件验证成功")
        else:
            print("⚠ 警告: 未找到模型文件，请检查下载是否完整")

    except ImportError as e:
        print(f"错误: 缺少必要的库，请先安装依赖:")
        print("pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"下载失败: {e}")
        print("\n可能的原因:")
        print("1. 网络连接问题")
        print("2. Hugging Face访问受限")
        print("3. 磁盘空间不足")
        print("\n建议:")
        print("- 使用代理或VPN")
        print("- 尝试其他镜像源")
        print("- 检查磁盘空间")
        sys.exit(1)

def main():
    """主函数"""
    print("=" * 50)
    print("MiniOneRec Demo - 模型下载工具")
    print("=" * 50)

    # 检查是否已下载
    model_path = Path("./models/qwen2.5-7b-gptq")
    if model_path.exists() and any(model_path.glob("*.safetensors")):
        print(f"模型已存在: {model_path.absolute()}")
        print("如需重新下载，请先删除该目录")
        return

    # 下载模型
    download_model()

    print("\n" + "=" * 50)
    print("下载完成！现在可以运行演示:")
    print("python demo.py")
    print("=" * 50)

if __name__ == "__main__":
    main()