# ==============================
# DeepSeek + CrewAI 中文稳定模板
# ==============================

import os
import sys

# --------- 0. LiteLLM / 编码硬保护（必须最先）---------
os.environ["LITELLM_LOG"] = "ERROR"
os.environ["PYTHONIOENCODING"] = "utf-8"

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

# --------- 1. ASCII 安全封装（核心）---------
def ascii_safe(text: str) -> str:
    """把所有中文转为 LiteLLM 可安全处理的 ASCII"""
    if not isinstance(text, str):
        return text
    return text.encode("unicode_escape").decode("ascii")

# --------- 2. API Key ----------
DEEPSEEK_KEY = "你的有效DeepSeek_Key"
SERPER_KEY = "你的有效Serper_Key"

os.environ["OPENAI_API_KEY"] = DEEPSEEK_KEY   # CrewAI 强制读取这个
os.environ["SERPER_API_KEY"] = SERPER_KEY

# --------- 3. CrewAI ----------
from crewai import Agent, Task, Crew, LLM
from crewai_tools import SerperDevTool, FileWriterTool

# --------- 4. LLM（DeepSeek）---------
llm = LLM(
    model="deepseek/deepseek-chat",
    base_url="https://api.deepseek.com",
    api_key=DEEPSEEK_KEY,
)

# --------- 5. 工具 ----------
search_tool = SerperDevTool()
file_writer = FileWriterTool()

# --------- 6. Agents ----------
copywriter = Agent(
    role=ascii_safe("资深文案策划"),
    goal=ascii_safe("为 {topic} 创作有情绪、有画面感的爆款文案"),
    backstory=ascii_safe("来自4A广告公司的创意总监，擅长情绪化表达"),
    llm=llm,
    tools=[search_tool],
    verbose=True,
)

reviewer = Agent(
    role=ascii_safe("资深内容编辑"),
    goal=ascii_safe("润色文案，使其更有感染力和可读性"),
    backstory=ascii_safe("对文字极其挑剔的专业编辑"),
    llm=llm,
    verbose=True,
)

# --------- 7. Tasks ----------
task_write = Task(
    description=ascii_safe("围绕主题 {topic} 写一篇 200 字以内的情绪文案"),
    expected_output=ascii_safe("一篇完整的中文文案"),
    agent=copywriter,
)

task_review = Task(
    description=ascii_safe("在不改变主题的前提下，优化文案的节奏与情绪"),
    expected_output=ascii_safe("润色后的终稿文案"),
    agent=reviewer,
)

task_save = Task(
    description=ascii_safe("把最终文案保存为 final.md"),
    expected_output=ascii_safe("文件保存成功"),
    agent=reviewer,
    tools=[file_writer],
)

# --------- 8. Crew ----------
crew = Crew(
    agents=[copywriter, reviewer],
    tasks=[task_write, task_review, task_save],
    manager_llm=llm,   # 启用 Manager 模式（但不触发编码 bug）
    verbose=True,
)

# --------- 9. Run ----------
if __name__ == "__main__":
    try:
        result = crew.kickoff(
            inputs={
                "topic": ascii_safe("凌晨三点的加班伴侣")
            }
        )
        print("\n====== 最终输出 ======\n")
        print(result)

    except Exception as e:
        print("\n❌ 运行出错：\n", e)
