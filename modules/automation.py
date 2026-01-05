# modules/automation.py
import win32com.client as win32
import pyautogui
import pyperclip
import time

class DesktopAgent:
    def __init__(self):
        self.word = None
    
    def _connect_word(self):
        try: self.word = win32.GetActiveObject("Word.Application")
        except: self.word = win32.Dispatch("Word.Application")
        self.word.Visible = True
        return self.word

    def get_context(self):
        try:
            word = win32.GetActiveObject("Word.Application")
            if word.Documents.Count > 0:
                if len(word.Selection.Text) > 1: return word.Selection.Text
                return word.ActiveDocument.Content.Text
        except: pass
        return ""

    def stream_write_to_word(self, generator, mode="append"):
        self._connect_word()
        if self.word.Documents.Count == 0: self.word.Documents.Add()
        if mode == "replace":
            if len(self.word.Selection.Text) < 2: self.word.ActiveDocument.Content.Delete()
            else: self.word.Selection.Delete()

        full_text = ""
        for chunk in generator:
            content = chunk.choices[0].delta.content
            if content:
                clean_content = content.replace("*", "").replace("#", "")
                self.word.Selection.TypeText(clean_content)
                full_text += clean_content
        self.word.Selection.TypeParagraph()
        return full_text

    def close_active_window(self):
        pyautogui.hotkey('alt', 'f4')
        
    def open_app(self, name):
        pyautogui.press('win'); time.sleep(0.2)
        pyperclip.copy(name); pyautogui.hotkey('ctrl', 'v'); time.sleep(0.5)
        pyautogui.press('enter')