# main.py
import threading
import webbrowser
from modules import vision, voice, brain, automation

# 全局状态
ai_status = "System Ready"

def update_status(text):
    global ai_status
    ai_status = text

def get_status():
    return ai_status

def on_voice_command(text):
    print(f"🗣️: {text}")
    update_status("Thinking...")
    voice.play_sound("ack")
    
    agent = automation.DesktopAgent()
    context = agent.get_context()
    
    plan = brain.think(text, context)
    action = plan.get("action")
    print(f"⚙️ 决策: {action}")
    
    if action == "word_write":
        voice.speak("正在生成...", update_status)
        update_status("Typing...")
        stream = brain.stream_generate(plan.get("prompt"), context)
        agent.stream_write_to_word(stream, plan.get("mode", "append"))
        voice.play_sound("done")
        
    elif action == "close_window":
        voice.speak("关闭窗口", update_status)
        agent.close_active_window()
        
    elif action == "open_app":
        voice.speak(f"启动 {plan.get('name')}", update_status)
        agent.open_app(plan.get("name"))
        
    elif action == "browser":
        voice.speak("正在搜索", update_status)
        webbrowser.open(f"https://www.baidu.com/s?wd={plan.get('keyword')}")
        
    elif action == "chat":
        voice.speak(plan.get("reply"), update_status)
    
    update_status("Listening...")

if __name__ == "__main__":
    # 1. 启动语音线程
    t_voice = threading.Thread(target=voice.listen_loop, args=(on_voice_command,))
    t_voice.daemon = True
    t_voice.start()
    print(">>> 语音模块就绪")

    # 2. 主线程启动视觉
    print(">>> 视觉模块就绪 (按 q 退出)")
    vision.run_vision(get_status)