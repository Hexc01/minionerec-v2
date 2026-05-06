# 快速开始指南

## 前提条件

1. Python 3.11 或更高版本
2. 至少 8GB 内存
3. 稳定的网络连接（用于下载模型）

## 本地运行

### 方法1: 使用运行脚本（推荐）

```bash
# 1. 进入项目目录
cd minionerec-demo

# 2. 运行脚本
./run.sh
```

脚本会自动：
- 检查Python环境
- 创建conda环境（可选）
- 安装依赖
- 下载模型（如果未下载）
- 运行演示

### 方法2: 手动运行

```bash
# 1. 创建conda环境（可选但推荐）
conda create -n minionerec python=3.11 -y
conda activate minionerec

# 2. 安装依赖
pip install -r requirements.txt

# 3. 下载模型
python download_model.py

# 4. 运行演示
python demo.py
```

## 使用Google Colab（免费GPU）

1. 打开 [Google Colab](https://colab.research.google.com)
2. 点击「文件」->「上传notebook」
3. 上传 `minionerec_colab.ipynb` 文件
4. 点击「运行时」->「更改运行时类型」-> 选择「GPU」
5. 按顺序运行所有代码单元格

## 使用Kaggle（免费GPU）

1. 打开 [Kaggle](https://www.kaggle.com)
2. 创建新的notebook
3. 在设置中开启GPU
4. 复制colab notebook中的代码到Kaggle notebook
5. 运行代码

## 常见问题

### Q: 模型下载失败怎么办？

A: 可能的原因：
- 网络连接问题：尝试使用代理或VPN
- Hugging Face访问受限：尝试使用镜像源
- 磁盘空间不足：确保至少有10GB可用空间

### Q: GPU显存不足怎么办？

A: 尝试以下方法：
1. 使用更小的模型（如3B参数）
2. 减少batch size
3. 使用CPU offloading
4. 重启运行时释放显存

### Q: 如何使用自己的数据？

A: 修改 `config.py` 中的数据路径，并准备符合格式的数据文件。

### Q: 如何调整推荐参数？

A: 修改 `config.py` 中的 `MODEL_CONFIG` 部分：
- `temperature`: 控制生成多样性（0.1-1.0）
- `top_p`: 核采样参数（0.1-1.0）
- `max_length`: 最大生成长度

## 下一步

1. 尝试不同的用户历史记录
2. 调整模型参数优化推荐效果
3. 使用真实数据集进行测试
4. 集成到自己的应用中

## 获取帮助

如果遇到问题，请检查：
1. Python版本是否正确
2. 依赖是否安装完整
3. 模型是否下载成功
4. GPU显存是否足够

## 项目结构

```
minionerec-demo/
├── README.md              # 项目说明
├── GETTING_STARTED.md     # 本文件
├── requirements.txt       # Python依赖
├── config.py             # 配置文件
├── download_model.py     # 模型下载脚本
├── demo.py              # 演示主程序
├── run.sh               # 运行脚本
├── minionerec_colab.ipynb # Colab notebook
└── data/                # 数据目录
```