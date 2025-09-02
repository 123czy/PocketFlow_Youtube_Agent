# 🎥 YouTube 视频内容简化器 - 用 5 岁小孩能理解的方式解释

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![PocketFlow](https://img.shields.io/badge/Built%20with-PocketFlow-green.svg)

> 有一个 5 小时的 YouTube 视频但没有时间观看？这个 LLM 应用程序提取主要话题并用 5 岁小孩能理解的方式解释给你，让你在几分钟内就能掌握要点。

<div align="center">
  <img src="./assets/front.png" width="700"/>
</div>

## ✨ 功能特点

- 🎯 **智能话题提取**: 自动识别视频中最有趣的 5 个话题
- ❓ **问题生成**: 为每个话题生成 3 个引人思考的问题
- 🧒 **ELI5 解释**: 用简单易懂的语言解释复杂概念
- 📄 **美观输出**: 生成格式化的 HTML 报告
- 🔄 **批量处理**: 支持多个话题的并行处理
- 🛡️ **错误处理**: 内置重试机制和错误恢复

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 LLM

在 [`utils/call_llm.py`](./utils/call_llm.py) 中设置你的 LLM 凭据：

```python
def call_llm(prompt):
    from openai import OpenAI
    client = OpenAI(api_key="YOUR_API_KEY_HERE")
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
```

验证配置是否正确：

```bash
python utils/call_llm.py
```

### 3. 运行程序

```bash
# 通过命令行参数
python main.py --url "https://www.youtube.com/watch?v=example"

# 或者交互式输入
python main.py
```

### 4. 查看结果

处理完成后，在 `examples/` 目录下会生成对应的 HTML 文件，用浏览器打开即可查看结果。

## 📁 项目结构

```
PocketFlow-Tutorial-Youtube-Made-Simple/
├── main.py                 # 主程序入口
├── flow.py                 # 核心流程定义
├── requirements.txt        # 依赖包列表
├── docs/
│   └── design.md          # 设计文档
├── utils/                 # 工具函数
│   ├── call_llm.py        # LLM调用封装
│   ├── youtube_processor.py # YouTube视频处理
│   ├── html_generator.py  # HTML生成器
│   └── html_parser.py     # HTML解析器
├── static/                # 静态资源
│   ├── index.html         # 主页
│   ├── youtube.html       # YouTube页面
│   └── chatbot.html       # 聊天机器人界面
├── examples/              # 示例输出
└── assets/                # 图片资源
```

## 🔧 核心组件

### 1. 流程设计

项目使用 [PocketFlow](https://github.com/The-Pocket/PocketFlow) 框架构建，采用节点化的工作流：

```mermaid
flowchart TD
    A[处理YouTube URL] --> B[提取话题和问题]
    B --> C[批量处理内容]
    C --> D[生成HTML输出]

    subgraph C[内容处理]
        E[重写话题标题]
        F[重写问题]
        G[生成ELI5答案]
    end
```

### 2. 主要节点

- **ProcessYouTubeURL**: 提取视频信息和字幕
- **ExtractTopicsAndQuestions**: 识别关键话题并生成问题
- **ProcessContent**: 批量处理每个话题（重写标题、问题，生成答案）
- **GenerateHTML**: 生成最终的 HTML 报告

### 3. 数据结构

```python
shared = {
    "video_info": {
        "url": str,           # YouTube URL
        "title": str,         # 视频标题
        "transcript": str,    # 完整字幕
        "thumbnail_url": str, # 缩略图URL
    },
    "topics": [
        {
            "title": str,              # 原始话题标题
            "rephrased_title": str,    # 重写后的话题标题
            "questions": [
                {
                    "original": str,   # 原始问题
                    "rephrased": str,  # 重写后的问题
                    "answer": str      # ELI5答案
                }
            ]
        }
    ],
    "html_output": str  # 最终HTML内容
}
```

## 📊 示例输出

项目已处理了多个知名 YouTube 视频，包括：

- **NVIDIA CEO Jensen Huang 的未来愿景**
- **Elon Musk 关于 AI、外星人、政治的讨论**
- **Jeff Dean & Noam Shazeer - 从 PageRank 到 AGI 的 25 年**
- **Satya Nadella - 微软的 AGI 计划**

查看 `examples/` 目录下的 HTML 文件可以看到完整的处理结果。

## 🛠️ 技术栈

- **框架**: [PocketFlow](https://github.com/The-Pocket/PocketFlow) - 100 行代码的 LLM 框架
- **LLM**: OpenAI GPT-4o / Anthropic Claude
- **视频处理**: youtube-transcript-api
- **HTML 生成**: BeautifulSoup4
- **数据格式**: YAML

## 🎓 学习资源

### YouTube 教程

<div align="center">
  <a href="https://youtu.be/wc9O-9mcObc" target="_blank">
    <img src="./assets/youtube.png" width="500" alt="YouTube教程">
  </a>
</div>


## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- 基于 [PocketFlow](https://github.com/The-Pocket/PocketFlow) 框架构建
- 感谢所有开源贡献者的支持

