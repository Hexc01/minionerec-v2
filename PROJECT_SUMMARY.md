# MiniOneRec Demo 项目总结

## 项目概述

本项目是基于 [MiniOneRec](https://github.com/AkaliKong/MiniOneRec) 的简化演示版本，专门设计用于在免费GPU资源上运行7B参数模型。

## 已创建的文件

### 核心文件
1. **README.md** - 项目主文档，包含详细说明
2. **GETTING_STARTED.md** - 快速开始指南
3. **requirements.txt** - Python依赖列表
4. **config.py** - 配置文件

### 主要程序
5. **demo.py** - 演示主程序，包含完整的推荐流程
6. **download_model.py** - 模型下载脚本
7. **example.py** - 使用示例，展示如何自定义推荐

### 工具脚本
8. **test.py** - 测试脚本，验证环境配置
9. **setup.sh** - 环境设置脚本
10. **run.sh** - 一键运行脚本

### Notebook
11. **minionerec_colab.ipynb** - Google Colab notebook

### 数据目录
12. **data/** - 数据目录

## 免费GPU资源推荐

### 1. Google Colab (最推荐)
- **GPU**: NVIDIA Tesla T4 (16GB显存)
- **优势**: 免费、易用、支持Jupyter notebook
- **限制**: 连续使用12小时后断开
- **使用方法**: 上传 `minionerec_colab.ipynb` 到Colab

### 2. Kaggle
- **GPU**: NVIDIA Tesla P100 (16GB显存)
- **优势**: 免费、支持GPU、有社区
- **限制**: 每周30小时GPU使用时间
- **使用方法**: 创建notebook并开启GPU

### 3. 百度AI Studio
- **GPU**: NVIDIA Tesla V100 (32GB显存)
- **优势**: 显存大、适合大规模实验
- **限制**: 每天有限额，需要申请

### 4. 阿里云天池
- **GPU**: NVIDIA Tesla V100/P100
- **优势**: 适合竞赛项目
- **限制**: 有限免费额度

## 快速开始步骤

### 本地运行
```bash
# 1. 进入项目目录
cd minionerec-demo

# 2. 运行环境设置
./setup.sh

# 3. 运行演示
./run.sh
```

### 使用Colab (推荐)
1. 打开 [Google Colab](https://colab.research.google.com)
2. 上传 `minionerec_colab.ipynb`
3. 选择GPU运行时
4. 按顺序运行所有代码单元格

## 技术特点

1. **量化模型**: 使用GPTQ-Int4量化，显存需求降至4GB
2. **简化流程**: 去除了复杂的SID构建和RL训练阶段
3. **模块化设计**: 易于扩展和定制
4. **完整示例**: 包含完整的推荐流程示例

## 使用场景

1. **学习推荐系统**: 了解生成式推荐的基本原理
2. **快速原型**: 快速搭建推荐系统原型
3. **教学演示**: 用于教学和演示推荐系统工作原理
4. **小型项目**: 适合小型推荐系统项目

## 注意事项

1. 首次运行需要下载模型（约4GB），请确保网络稳定
2. 免费GPU资源有限，建议先在小数据集上测试
3. 如果遇到显存不足，可以尝试重启运行时
4. 建议使用Google Colab或Kaggle进行初步测试

## 下一步

1. 运行 `./setup.sh` 设置环境
2. 运行 `./run.sh` 开始演示
3. 查看 `example.py` 了解如何自定义推荐
4. 查看 `README.md` 了解更多详情

## 项目结构

```
minionerec-demo/
├── README.md              # 项目说明
├── GETTING_STARTED.md     # 快速开始指南
├── PROJECT_SUMMARY.md     # 本文件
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

## 获取帮助

如果遇到问题，请检查：
1. Python版本是否为3.11+
2. 依赖是否安装完整
3. 模型是否下载成功
4. GPU显存是否足够

更多帮助请查看：
- `README.md` - 详细文档
- `GETTING_STARTED.md` - 快速开始
- `test.py` - 环境测试