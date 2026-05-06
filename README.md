# MiniOneRec Demo

基于 [MiniOneRec](https://github.com/AkaliKong/MiniOneRec) 的简化演示版本，适合在免费GPU资源上运行7B模型。

## 免费GPU资源推荐

### 1. Google Colab (推荐)
- **GPU**: NVIDIA Tesla T4 (16GB显存)
- **限制**: 连续使用12小时后断开，空闲90分钟后断开
- **链接**: [colab.research.google.com](https://colab.research.google.com)
- **使用方法**: 
  1. 上传本项目的notebook到Colab
  2. 选择"运行时" -> "更改运行时类型" -> "GPU"
  3. 运行代码

### 2. Kaggle
- **GPU**: NVIDIA Tesla P100 (16GB显存) 或 T4
- **限制**: 每周30小时GPU使用时间
- **链接**: [kaggle.com](https://www.kaggle.com)
- **使用方法**:
  1. 创建新的notebook
  2. 在设置中开启GPU
  3. 上传数据集和代码

### 3. 百度AI Studio
- **GPU**: NVIDIA Tesla V100 (32GB显存)
- **限制**: 每天有限额，需要申请
- **链接**: [aistudio.baidu.com](https://aistudio.baidu.com)
- **使用方法**:
  1. 创建项目
  2. 选择GPU环境
  3. 上传代码和数据

### 4. 阿里云天池
- **GPU**: NVIDIA Tesla V100/P100
- **限制**: 有限免费额度
- **链接**: [tianchi.aliyun.com](https://tianchi.aliyun.com)

## 本地运行建议

如果要在本地运行7B模型，建议：
1. 使用量化版本 (4-bit/8-bit)
2. 使用更小的模型 (如3B参数)
3. 使用CPU offloading

## 快速开始

### 1. 环境设置
```bash
# 创建conda环境
conda create -n minionerec python=3.11 -y
conda activate minionerec

# 安装依赖
pip install -r requirements.txt
```

### 2. 下载模型
```bash
# 下载量化版7B模型 (约4GB)
python download_model.py
```

### 3. 运行演示
```bash
# 运行简化版推荐系统
python demo.py
```

## 项目结构

```
minionerec-demo/
├── README.md              # 项目说明
├── GETTING_STARTED.md     # 快速开始指南
├── requirements.txt       # Python依赖
├── download_model.py      # 模型下载脚本
├── demo.py               # 演示主程序
├── config.py             # 配置文件
├── test.py               # 测试脚本
├── example.py            # 使用示例
├── setup.sh              # 环境设置脚本
├── run.sh                # 运行脚本
├── minionerec_colab.ipynb # Colab notebook
└── data/                 # 数据目录
```

## 快速开始

### 方法1: 一键运行（推荐）
```bash
# 克隆项目
git clone <repository-url>
cd minionerec-demo

# 运行设置脚本
./setup.sh

# 运行演示
./run.sh
```

### 方法2: 手动运行
```bash
# 1. 创建conda环境
conda create -n minionerec python=3.11 -y
conda activate minionerec

# 2. 安装依赖
pip install -r requirements.txt

# 3. 下载模型
python download_model.py

# 4. 运行演示
python demo.py
```

### 方法3: 使用Google Colab（免费GPU）
1. 打开 [Google Colab](https://colab.research.google.com)
2. 上传 `minionerec_colab.ipynb` 文件
3. 选择GPU运行时
4. 按顺序运行所有代码单元格

## 功能特性

- **简化版推荐系统**: 基于Qwen2.5-7B-Instruct模型
- **量化支持**: 使用GPTQ-Int4量化，显存需求降至4GB
- **免费GPU支持**: 支持Google Colab、Kaggle等免费GPU平台
- **模块化设计**: 易于扩展和定制
- **完整示例**: 包含完整的推荐流程示例

## 使用场景

1. **学习推荐系统**: 了解生成式推荐的基本原理
2. **快速原型**: 快速搭建推荐系统原型
3. **教学演示**: 用于教学和演示推荐系统工作原理
4. **小型项目**: 适合小型推荐系统项目

## 配置说明

### 模型配置 (config.py)
```python
MODEL_CONFIG = {
    "model_path": "./models/qwen2.5-7b-gptq",  # 模型路径
    "max_length": 512,                          # 最大生成长度
    "temperature": 0.7,                         # 生成温度
    "top_p": 0.9,                              # 核采样参数
    "load_in_4bit": True,                      # 4-bit量化
}
```

### 数据配置
```python
DATA_CONFIG = {
    "data_dir": "./data",                      # 数据目录
    "max_history_length": 10,                  # 最大历史长度
    "top_k_recommendations": 5,               # 推荐数量
}
```

## 免费GPU资源详细对比

| 平台 | GPU类型 | 显存 | 限制 | 适合场景 |
|------|---------|------|------|----------|
| Google Colab | Tesla T4 | 16GB | 12小时/次 | 快速测试、学习 |
| Kaggle | P100/T4 | 16GB | 30小时/周 | 中等规模实验 |
| 百度AI Studio | V100 | 32GB | 每日限额 | 大规模实验 |
| 阿里云天池 | V100/P100 | 16-32GB | 有限额度 | 竞赛项目 |

## 常见问题

### Q: 模型下载失败怎么办？
A: 尝试使用代理或VPN，或者使用Hugging Face镜像源。

### Q: GPU显存不足怎么办？
A: 使用量化模型（已默认启用），或减少batch size。

### Q: 如何使用自己的数据？
A: 修改 `config.py` 中的数据路径，并准备符合格式的数据文件。

### Q: 如何调整推荐效果？
A: 修改 `config.py` 中的温度参数（temperature）和核采样参数（top_p）。

## 扩展功能

1. **添加新物品**: 修改 `demo.py` 中的 `sample_items` 列表
2. **自定义推荐逻辑**: 修改 `get_recommendations` 方法
3. **集成真实数据**: 准备符合格式的数据文件
4. **部署到生产环境**: 添加API接口和Web界面

## 注意事项

1. 免费GPU资源有限，建议先在小数据集上测试
2. 7B模型需要至少16GB显存，使用量化可降低需求
3. 首次运行需要下载模型，请确保网络稳定
4. 建议使用Google Colab或Kaggle进行初步测试
5. 生产环境建议使用更强大的GPU资源

## 相关资源

- [MiniOneRec原项目](https://github.com/AkaliKong/MiniOneRec)
- [Qwen2.5模型](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- [Hugging Face文档](https://huggingface.co/docs)
- [PyTorch文档](https://pytorch.org/docs)

## 许可证

本项目基于Apache 2.0许可证开源。