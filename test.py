#!/usr/bin/env python3
"""
测试脚本 - 验证MiniOneRec Demo的基本功能
"""

import sys
import torch
from pathlib import Path

def test_imports():
    """测试必要的库是否已安装"""
    print("测试1: 检查必要的库...")

    required_libs = [
        'torch',
        'transformers',
        'accelerate',
        'bitsandbytes',
        'peft',
        'datasets',
        'sentencepiece',
        'protobuf',
        'scipy',
        'sklearn',
        'numpy',
        'pandas',
        'tqdm',
        'requests',
        'tiktoken',
        'einops',
        'safetensors',
        'huggingface_hub'
    ]

    missing_libs = []
    for lib in required_libs:
        try:
            __import__(lib)
            print(f"  ✓ {lib}")
        except ImportError:
            missing_libs.append(lib)
            print(f"  ✗ {lib} - 未安装")

    if missing_libs:
        print(f"\n缺少 {len(missing_libs)} 个库，请运行:")
        print("pip install -r requirements.txt")
        return False

    print("所有必要的库已安装!")
    return True

def test_gpu():
    """测试GPU是否可用"""
    print("\n测试2: 检查GPU...")

    if torch.cuda.is_available():
        gpu_name = torch.cuda.get_device_name(0)
        gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1024**3
        print(f"  ✓ GPU可用: {gpu_name}")
        print(f"  ✓ 显存: {gpu_memory:.1f}GB")

        if gpu_memory < 15:
            print("  ⚠ 警告: 显存可能不足，建议使用量化模型")
        return True
    else:
        print("  ⚠ 警告: 未检测到GPU")
        print("  演示将在CPU模式下运行（速度较慢）")
        return True  # CPU模式也可以运行

def test_model():
    """测试模型是否已下载"""
    print("\n测试3: 检查模型...")

    model_path = Path("./models/qwen2.5-7b-gptq")
    if not model_path.exists():
        print(f"  ✗ 模型目录不存在: {model_path}")
        print("  请运行: python download_model.py")
        return False

    model_files = list(model_path.glob("*.safetensors")) + list(model_path.glob("*.bin"))
    if not model_files:
        print(f"  ✗ 未找到模型文件")
        print("  请运行: python download_model.py")
        return False

    print(f"  ✓ 模型目录存在: {model_path}")
    print(f"  ✓ 找到 {len(model_files)} 个模型文件")
    return True

def test_config():
    """测试配置文件"""
    print("\n测试4: 检查配置文件...")

    try:
        import config
        print("  ✓ 配置文件加载成功")

        # 检查必要的配置项
        required_configs = ['MODEL_CONFIG', 'DATA_CONFIG', 'TRAIN_CONFIG', 'EVAL_CONFIG']
        for config_name in required_configs:
            if hasattr(config, config_name):
                print(f"  ✓ {config_name} 配置存在")
            else:
                print(f"  ✗ {config_name} 配置缺失")
                return False

        return True
    except Exception as e:
        print(f"  ✗ 配置文件加载失败: {e}")
        return False

def test_data():
    """测试数据目录"""
    print("\n测试5: 检查数据目录...")

    data_dir = Path("./data")
    if not data_dir.exists():
        print(f"  ✗ 数据目录不存在: {data_dir}")
        return False

    print(f"  ✓ 数据目录存在: {data_dir}")

    # 检查示例数据文件
    sample_file = data_dir / "sample_items.json"
    if sample_file.exists():
        print(f"  ✓ 示例数据文件存在: {sample_file}")
    else:
        print(f"  ⚠ 警告: 示例数据文件不存在: {sample_file}")
        print("    演示将使用内置的示例数据")

    return True

def test_demo_import():
    """测试演示模块是否可以导入"""
    print("\n测试6: 检查演示模块...")

    try:
        # 尝试导入演示模块
        sys.path.insert(0, '.')
        import demo
        print("  ✓ 演示模块导入成功")

        # 检查演示类是否存在
        if hasattr(demo, 'MiniOneRecDemo'):
            print("  ✓ MiniOneRecDemo 类存在")
            return True
        else:
            print("  ✗ MiniOneRecDemo 类不存在")
            return False
    except Exception as e:
        print(f"  ✗ 演示模块导入失败: {e}")
        return False

def run_all_tests():
    """运行所有测试"""
    print("=" * 60)
    print("MiniOneRec Demo - 测试套件")
    print("=" * 60)

    tests = [
        ("必要的库", test_imports),
        ("GPU可用性", test_gpu),
        ("模型文件", test_model),
        ("配置文件", test_config),
        ("数据目录", test_data),
        ("演示模块", test_demo_import),
    ]

    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"  ✗ 测试 '{test_name}' 出现异常: {e}")
            results.append((test_name, False))

    # 打印测试结果摘要
    print("\n" + "=" * 60)
    print("测试结果摘要:")
    print("=" * 60)

    passed = 0
    failed = 0
    warnings = 0

    for test_name, result in results:
        if result:
            print(f"✓ {test_name}: 通过")
            passed += 1
        else:
            print(f"✗ {test_name}: 失败")
            failed += 1

    print(f"\n总计: {len(results)} 个测试")
    print(f"  通过: {passed}")
    print(f"  失败: {failed}")

    if failed == 0:
        print("\n🎉 所有测试通过！可以运行演示:")
        print("   python demo.py")
        return True
    else:
        print(f"\n⚠ 有 {failed} 个测试失败，请检查上述错误信息")
        return False

def main():
    """主函数"""
    success = run_all_tests()
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()