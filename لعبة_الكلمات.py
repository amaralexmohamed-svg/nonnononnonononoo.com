import tkinter as tk
from tkinter import messagebox
import random

WORDS = {
    "حاسوب": "جهاز إلكتروني يعالج البيانات ويخزنها",
    "برمجة": "كتابة تعليمات للحاسوب بلغة خاصة",
    "شاشة": "جهاز لعرض الصور والنصوص",
    "ماوس": "أداة تحكم في حركة المؤشر",
    "كيبورد": "لوحة مفاتيح لإدخال النصوص والأوامر",
    "إنترنت": "شبكة عالمية تربط ملايين الحواسيب",
    "ملف": "مجموعة منظمة من البيانات المحفوظة",
    "طابعة": "جهاز يطبع النصوص والصور على الورق",
    "ذاكرة": "وحدة تخزين مؤقتة للبيانات في الحاسوب",
    "متصفح": "برنامج لعرض صفحات الويب"
}
PAGE_SIZE = 4
MAX_PAGES = 5

class MatchGame:
    def __init__(self, root):
        self.root = root
        self.root.title("لعبة توصيل الكلمات والمعاني (إصدار محسن)")
        self.root.geometry("750x550")
        self.root.config(bg="#e3f2fd")
        self.score = 0
        self.wrong = 0
        self.current_page = 1
        self.selected_meaning_btn = None
        self.selected_meaning_text = None
        self.all_word_list = list(WORDS.keys())
        random.shuffle(self.all_word_list)
        self.current_words = []
        self.word_buttons = []
        self.meaning_buttons = []
        self.build_ui()
        self.load_page()
    def build_ui(self):
        title = tk.Label(self.root, text="لعبة توصيل المفردات بمعانيها",
                         font=("Arial", 20, "bold"),
                         bg="#e3f2fd", fg="#0d47a1")
        title.pack(pady=10)

        info = tk.Frame(self.root, bg="#e3f2fd")
        info.pack(pady=5)

        self.score_lbl = tk.Label(info, text="النقاط: 0",
                                  font=("Arial", 12, "bold"),
                                  bg="#e3f2fd", fg="#2e7d32")
        self.score_lbl.grid(row=0, column=0, padx=15)

        self.wrong_lbl = tk.Label(info, text="الأخطاء: 0",
                                  font=("Arial", 12, "bold"),
                                  bg="#e3f2fd", fg="#b71c1c")
        self.wrong_lbl.grid(row=0, column=1, padx=15)

        self.page_lbl = tk.Label(info, text="الصفحة: 1 / 5",
                                 font=("Arial", 12, "bold"),
                                 bg="#e3f2fd", fg="#000000")
        self.page_lbl.grid(row=0, column=2, padx=15)
        main = tk.Frame(self.root, bg="#ffffff", bd=3, relief="ridge")
        main.pack(padx=20, pady=20, fill="both", expand=True)

        tk.Label(main, text="الكلمات:",
                 font=("Arial", 14, "bold"),
                 bg="#c8e6c9").pack(fill="x")
        self.words_frame = tk.Frame(main, bg="#f5fff5")
        self.words_frame.pack(pady=5)

        tk.Label(main, text="المعاني (اضغط ثم اختر الكلمة):",
                 font=("Arial", 14, "bold"),
                 bg="#ffccbc").pack(fill="x", pady=(10, 0))
        self.meanings_frame = tk.Frame(main, bg="#fff3e0")
        self.meanings_frame.pack(pady=5)

        bottom = tk.Frame(self.root, bg="#e3f2fd")
        bottom.pack(pady=10)

        self.next_btn = tk.Button(bottom, text="الصفحة التالية",
                                  font=("Arial", 12),
                                  bg="#2196f3", fg="white",
                                  command=self.manual_next_page,
                                  state="disabled")
        self.next_btn.pack(side="left", padx=10)

        exit_btn = tk.Button(bottom, text="خروج",
                             font=("Arial", 12),
                             bg="#f44336", fg="white",
                             command=self.root.quit)
        exit_btn.pack(side="left", padx=10)
    def load_page(self):
        # تصفير الاختيارات
        self.selected_meaning_btn = None
        self.selected_meaning_text = None

        # تنظيف الأزرار القديمة
        for b in self.word_buttons + self.meaning_buttons:
            b.destroy()
        self.word_buttons = []
        self.meaning_buttons = []

        start = (self.current_page - 1) * PAGE_SIZE
        end = start + PAGE_SIZE
        self.current_words = self.all_word_list[start:end]

        # لو لا توجد كلمات أخرى
        if not self.current_words:
            messagebox.showinfo("انتهت اللعبة",
                                f"انتهت كل الصفحات.\nالنقاط النهائية: {self.score}\nالأخطاء: {self.wrong}")
            self.next_btn.config(state="disabled")
            return

        self.page_lbl.config(text=f"الصفحة: {self.current_page} / {MAX_PAGES}")

        # إنشاء أزرار الكلمات
        for w in self.current_words:
            btn = tk.Button(self.words_frame, text=w,
                            font=("Arial", 14, "bold"),
                            width=15, height=2,
                            bg="#ffffff",
                            command=lambda word=w, b=None: self.word_clicked(word))
            btn.pack(pady=5)
            self.word_buttons.append(btn)

        # إنشاء أزرار المعاني
        meanings = [WORDS[w] for w in self.current_words]
        random.shuffle(meanings)
        for m in meanings:
            btn = tk.Button(self.meanings_frame, text=m,
                            font=("Arial", 12),
                            wraplength=400,
                            width=40, height=2,
                            bg="#fff3e0",
                            command=lambda meaning=m, b=None: self.meaning_clicked(meaning, btn))
            btn.pack(pady=5)
            self.meaning_buttons.append(btn)

        self.next_btn.config(state="disabled")
    def manual_next_page(self):
        if self.current_page < MAX_PAGES:
            self.current_page += 1
            self.load_page()
        else:
            messagebox.showinfo("انتهت اللعبة",
                                f"وصلت لآخر صفحة.\nالنقاط النهائية: {self.score}\nالأخطاء: {self.wrong}")
            self.next_btn.config(state="disabled")

    def meaning_clicked(self, meaning_text, btn):
        # إلغاء تمييز السابق
        if self.selected_meaning_btn is not None:
            self.selected_meaning_btn.config(bg="#fff3e0")

        self.selected_meaning_btn = btn
        self.selected_meaning_text = meaning_text
        btn.config(bg="#ffe082")

    def word_clicked(self, word_text):
        if self.selected_meaning_text is None:
            messagebox.showinfo("تنبيه", "اختر المعنى أولاً ثم اضغط على الكلمة.")
            return

        correct_meaning = WORDS[word_text]

        # البحث عن زر الكلمة
        word_btn = None
        for b in self.word_buttons:
            if b.cget("text") == word_text:
                word_btn = b
                break

        if word_btn is None or word_btn["state"] == "disabled":
            return

        if self.selected_meaning_text == correct_meaning:
            # إجابة صحيحة
            self.score += 10
            self.score_lbl.config(text=f"النقاط: {self.score}")

            word_btn.config(bg="#c8e6c9", state="disabled")
            self.selected_meaning_btn.config(bg="#c8e6c9", state="disabled")

        else:
            # إجابة خاطئة: تُحتسب ولا يمكن تعديلها
            if self.score > 0:
                self.score -= 1
            self.wrong += 1
            self.score_lbl.config(text=f"النقاط: {self.score}")
            self.wrong_lbl.config(text=f"الأخطاء: {self.wrong}")

            word_btn.config(bg="#ffcdd2", state="disabled")

        # تصفير الاختيار الحالي
        self.selected_meaning_btn = None
        self.selected_meaning_text = None

        # إنهاء الصفحة الحالية إذا انتهت كل الكلمات
        if all(b["state"] == "disabled" for b in self.word_buttons):
            if self.current_page < MAX_PAGES:
                self.current_page += 1
                self.load_page()
            else:
                messagebox.showinfo("انتهت اللعبة",
                                    f"انتهت كل الصفحات.\nالنقاط النهائية: {self.score}\nالأخطاء: {self.wrong}")
                self.next_btn.config(state="disabled")
if __name__ == "__main__":
    root = tk.Tk()
    game = MatchGame(root)
    root.mainloop()
