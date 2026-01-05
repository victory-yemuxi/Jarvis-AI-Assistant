# config.py
import os

# 视觉参数
CAM_W, CAM_H = 640, 480
FRAME_MARGIN = 120
CLICK_THRESHOLD = 30
FREEZE_THRESHOLD = 50

# 鼠标平滑参数
ONE_EURO_MIN_CUTOFF = 0.004
ONE_EURO_BETA = 0.4

# AI 参数
# 【用户只需修改这里】
API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx" 
BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
MODEL_NAME = "qwen-plus"
VOICE_ROLE = "zh-CN-XiaoxiaoNeural"

# 路径
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model")