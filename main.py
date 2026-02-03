import os
from dotenv import load_dotenv
from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. 加载 .env 文件中的变量 (确保你的 .env 就在项目根目录)
load_dotenv()
def analyze_audit_info():
    # 2. 初始化 DeepSeek 模型
    # 如果你想用 R1 推理模型，可以改为 'deepseek-reasoner'
    llm = ChatDeepSeek(
        model='deepseek-chat',
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        temperature=0.7  # 稍微提高随机性以获得“有趣”的观点
    )

    # 3. 编写提示词模板
    prompt = ChatPromptTemplate.from_messages([
        ("system", "你是一位资深的电信行业分析专家。"),
        ("user", """
        请对以下提供的电信审计或业务信息进行分析：
        ---
        内容：{content}
        ---
        要求：
        1. 提供一个 100 字以内的简短总结。
        2. 提出 2 个基于该内容的有趣、深刻或有前瞻性的观点。
        """)
    ])

    # 4. 构建链 (LCEL 语法)
    chain = prompt | llm | StrOutputParser()
    # 测试数据（你可以替换为从 PDF/PPT 提取出的文本）
    input_text = """
        某省份 5G 基站现场审计记录显示：部分偏远地区基站电力供应依赖于小型柴油发电机，
        且存在由于环境湿度过高导致的设备锈蚀现象。同时发现，当地基站租赁合同中存在
        多处关于维护责任归属的模糊条款，导致故障修复平均时长超出标准 15%。
        """

    # 5. 执行并返回结果
    try:
        result = chain.invoke({"content": input_text})
        print("--- 正在分析 ---")
        print(result)
    except Exception as e:
        return f"调用出错: {e}"

if __name__ == "__main__":
    analyze_audit_info()