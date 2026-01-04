# WriterReviewerMultiAgent - 多智能体文案创作系统

一个基于 CrewAI 框架构建的智能文案创作系统，通过多个专业 Agent 协作，实现从创作、审核到优化的全流程自动化。

## 📋 项目简介

本项目使用多智能体（Multi-Agent）架构，模拟真实的文案创作团队工作流程：
- **文案策划**：负责创作初稿，支持联网搜索获取最新信息
- **内容审核**：负责审核文案质量，确保合规性和品牌调性
- **文件管理**：负责将最终文案保存为 Markdown 文件
- **迭代优化**：通过多轮评价和重写，持续优化文案质量

## ✨ 功能特性

- 🤖 **多智能体协作**：三个专业 Agent 分工明确，协同工作
- 🔍 **联网搜索能力**：文案策划 Agent 可实时搜索相关信息
- 📝 **自动审核优化**：多轮迭代优化，确保文案质量达标（≥8分）
- 💾 **自动保存**：最终文案自动保存为 Markdown 文件
- 🎯 **小红书风格**：专门针对小红书平台的文案风格优化

## 🛠️ 技术栈

- **CrewAI**：多智能体框架
- **DeepSeek API**：大语言模型服务
- **Serper API**：联网搜索服务
- **Python 3.x**

## 📦 安装步骤

### 1. 克隆项目

```bash
git clone <repository-url>
cd WriterReviewerMultiAgent
```

### 2. 安装依赖

```bash
pip install crewai crewai-tools
```

或者使用 requirements.txt（如果存在）：

```bash
pip install -r requirements.txt
```

### 3. 配置 API Keys

在 `main.py` 中配置以下 API Keys：

```python
# DeepSeek API Key（必需）
llm = LLM(
    model="deepseek/deepseek-chat",
    base_url="https://api.deepseek.com",
    api_key="你的DeepSeek_API_Key"
)

# Serper API Key（可选，用于联网搜索）
os.environ["SERPER_API_KEY"] = "你的Serper_API_Key"
```

**获取 API Keys：**
- **DeepSeek API**：访问 [DeepSeek Platform](https://platform.deepseek.com/) 注册并获取 API Key
- **Serper API**：访问 [Serper.dev](https://serper.dev/) 注册并获取 API Key（免费额度可用）

## 🚀 使用方法

### 基本使用

直接运行主程序：

```bash
python main.py
```

### 自定义主题

修改 `main.py` 中的主题参数：

```python
result = my_crew.kickoff(inputs={"topic": "你的主题"})
```

例如：
- `"凌晨三点的加班伴侣"`
- `"春日午后的一杯咖啡"`
- `"周末宅家的幸福感"`

### 调整优化参数

在 `main.py` 中可以调整以下参数：

```python
MAX_ROUNDS = 3      # 最大优化轮数
PASS_SCORE = 8      # 达标分数（满分10分）
```

## 📁 项目结构

```
WriterReviewerMultiAgent/
├── main.py              # 主程序文件
├── test.py              # 测试文件（可选）
├── final_copy.md        # 最终生成的文案文件
└── README.md            # 项目说明文档
```

## 🔄 工作流程

1. **文案创作阶段**
   - 文案策划 Agent 根据主题创作初稿
   - 可联网搜索相关信息，增强内容准确性

2. **内容审核阶段**
   - 内容审核 Agent 对初稿进行审核
   - 检查敏感词、逻辑性和品牌调性

3. **迭代优化阶段**（最多3轮）
   - 评价系统对文案进行评分（满分10分）
   - 如果分数 < 8分，自动重写优化
   - 重复直到达标或达到最大轮数

4. **文件保存阶段**
   - 文件管理 Agent 将最终文案保存为 `final_copy.md`

## ⚙️ Agent 配置说明

### 文案策划 Agent
- **角色**：资深文案策划
- **能力**：联网搜索、创意写作
- **工具**：SerperDevTool（搜索工具）

### 内容审核 Agent
- **角色**：内容合规与质量审核员
- **能力**：内容审核、质量把关
- **工具**：无（纯审核功能）

### 文件管理 Agent
- **角色**：文件管理员
- **能力**：文件保存
- **工具**：FileWriterTool（文件写入工具）

## 📝 输出示例

程序运行后会生成 `final_copy.md` 文件，包含最终优化后的文案内容。

## ⚠️ 注意事项

1. **API Key 安全**：建议将 API Keys 存储在环境变量中，不要直接写在代码里
2. **Windows 编码**：代码已自动处理 Windows 控制台的 UTF-8 编码问题
3. **网络连接**：如需使用联网搜索功能，确保网络连接正常
4. **API 配额**：注意 API 调用次数限制，避免超出配额

## 🔧 故障排除

### 问题：API Key 无效（401错误）
- 检查 API Key 是否正确配置
- 确认 API Key 是否过期或被撤销
- 验证 API Key 格式是否正确

### 问题：模型不存在（400错误）
- 确认模型名称是否正确：`deepseek/deepseek-chat`
- 检查 API base URL：`https://api.deepseek.com`

### 问题：编码错误
- 代码已自动处理 Windows 编码问题
- 如仍有问题，检查终端编码设置

## 📄 许可证

本项目仅供学习和研究使用。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📮 联系方式

如有问题或建议，请通过 Issue 反馈。

---

**Happy Writing! 🎉**

