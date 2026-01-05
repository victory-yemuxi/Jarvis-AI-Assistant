# modules/brain.py
from openai import OpenAI
import json
import config

client = OpenAI(api_key=config.API_KEY, base_url=config.BASE_URL)

SYSTEM_PROMPT = """
你是一个能够操作电脑的 AI。Strict JSON output.
Actions: "word_write", "close_window", "open_app", "browser", "chat"
"""

def think(text, context):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"指令：{text}\n上下文：{context[:500]}"}
    ]
    try:
        completion = client.chat.completions.create(
            model=config.MODEL_NAME, messages=messages, response_format={"type": "json_object"}
        )
        return json.loads(completion.choices[0].message.content)
    except:
        return {"action": "chat", "reply": "思考失败"}

def stream_generate(prompt, context):
    msgs = [
        {"role": "system", "content": "直接输出正文，不要Markdown。"},
        {"role": "user", "content": f"上下文：{context[:200]}\n任务：{prompt}"}
    ]
    return client.chat.completions.create(
        model=config.MODEL_NAME, messages=msgs, stream=True
    )