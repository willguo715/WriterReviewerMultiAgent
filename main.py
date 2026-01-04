import os
import sys
import re
from crewai import Agent, Task, Crew, LLM
from crewai_tools import SerperDevTool, FileWriterTool
# 1. 设置 Windows 控制台编码
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

# 2. 定义 LLM (使用 CrewAI 原生类)
llm = LLM(
    model="deepseek/deepseek-chat",
    base_url="https://api.deepseek.com",
    api_key="sk-630f4bca5cad4a3b806a710c0b67a586" # 建议后续移至环境变量
)

# 1. 配置 API Keys
os.environ["OPENAI_API_KEY"] = "sk-630f4bca5cad4a3b806a710c0b67a586"
os.environ["SERPER_API_KEY"] = "8325edc7b6b4e038f73a138c8adca76ccf043c16" # 用于搜索

# 2. 初始化搜索工具
search_tool = SerperDevTool()
file_writer_tool = FileWriterTool() # <--- 赋予 Agent 写文件的能力

# --- Agent 定义保持不变 ---
copywriter = Agent(
    role="资深文案策划",
    goal="针对 {topic} 创作一段极具吸引力、有传播力的社交媒体文案。",
    backstory="你是一位在 4A 广告公司工作了 10 年的创意总监，擅长洞察人性。",
    llm=llm,
    tools=[search_tool], # <--- 关键：赋予它搜索能力
)

editor = Agent(
    role='文件管理员',
    goal='将最终审定的文案保存为本地 Markdown 文件。',
    backstory='你负责归档所有高质量内容，确保文件名规范（如 copy_results.md）。',
    tools=[file_writer_tool], # <--- 专门负责“写”的 Agent
    verbose=True,
    llm=llm,
)

reviewer = Agent(
    role="内容合规与质量审核员",
    goal="审核文案内容，确保没有敏感词、逻辑严密且符合品牌调性。",
    backstory="你是一位严谨的编辑，对文字有洁癖。",
    llm=llm
)

# --- 任务定义保持不变 ---
task1 = Task(
    description="为一款名为'灵感咖啡'的新产品写一段 200 字左右的小红书风格文案。主题是：{topic}",
    expected_output="一段包含 Emoji、话题标签和动人故事的推文。",
    agent=copywriter
)

task2 = Task(
    description="对文案策划提供的初稿进行审核并优化。",
    expected_output="一份经过审核或优化后的最终版文案。",
    agent=reviewer
)

# 3. 构建初始 Crew 流程
my_crew = Crew(
    agents=[copywriter, reviewer, editor],
    tasks=[task1, task2],
    verbose=True,
    allow_delegation=True,
)

# 启动第一轮
result = my_crew.kickoff(inputs={"topic": "凌晨三点的加班伴侣"})
# 注意：CrewAI 2.x 的 kickoff 返回的是 CrewOutput 对象，需转为字符串
draft = str(result)

# --- 方法一的关键点：修改自定义调用函数 ---

def run_critic(llm_instance, draft_text):
    prompt = f"请对以下文案进行严格评价：\n\n{draft_text}\n\n请按以下格式输出：\n总分：X/10\n问题：\n1. ...\n2. ...\n3. ..."
    # CrewAI LLM 类没有 invoke，使用 call 方法
    # call 接收消息列表，返回字符串
    response = llm_instance.call([{"role": "user", "content": prompt}])
    return response

def run_rewriter(llm_instance, draft_text, feedback_text):
    prompt = f"原文案：{draft_text}\n\n评论员反馈：{feedback_text}\n\n请根据反馈进行优化重写，控制在 200 字左右，保持小红书风格。"
    response = llm_instance.call([{"role": "user", "content": prompt}])
    return response

# --- 循环迭代逻辑 ---
MAX_ROUNDS = 3
PASS_SCORE = 8

for i in range(MAX_ROUNDS):
    print(f"\n🔁 第 {i + 1} 轮反思与优化")

    # 获取反馈
    feedback = run_critic(llm, draft)
    print(f"\n--- 评价反馈 ---\n{feedback}")

    # 正则提取分数
    match = re.search(r"总分[:：]\s*(\d+)", feedback)
    score = int(match.group(1)) if match else 0
    print(f"当前得分: {score}")

    if score >= PASS_SCORE:
        print("✅ 分数达标，停止优化")
        break

    # 重写文案
    draft = run_rewriter(llm, draft, feedback)

print("\n🎉 最终版文案：\n")
print(draft)
print("\n💾 正在保存最终版文案...")
save_task = Task(
    description=f"将以下最终版内容保存到 'final_copy.md'：\n\n{draft}",
    expected_output="保存成功确认",
    agent=editor
)

crew_save = Crew(agents=[editor], tasks=[save_task])
crew_save.kickoff()

print("\n🎉 任务完成！请检查目录下的 final_copy.md")