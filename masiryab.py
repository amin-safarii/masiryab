import  tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import heapq
from PIL import Image, ImageTk


window = tk.Tk()
window.title("مسیریابی")
window.geometry("2048x1024")
window.configure(bg="#000000")


image = Image.open("iran4.png")
image = image.resize((612,350))
photo = ImageTk.PhotoImage(image)
image_lable = tk.Label(window, image=photo, bg="#000000")
image_lable.place(x=0, y=-150, relwidth=1, relheight=1)

first_lable = tk.Label(text="مسیریابی شهر های ایران", bg="#000000", font=("Lalezar-Regular", 30), fg="#1c4c81")
first_lable.place(x=580, y=10)

def open_help_window():
    window.withdraw()
    help_window = tk.Toplevel()
    help_window.configure(bg="#0f3253")
    help_window.geometry("2048x1024")
    help1 = tk.Label(help_window, text="با کلیک بر دکمه شروع وارد محیط اصلی برنامه شوید", fg="#468cd9", bg="#0f3253",font=("Lalezar-Regular", 20) )
    help1.place(x=1000, y=100)
    help2 = tk.Label(help_window, text="از بین لیست استان ها ایران استان مورد نظر خود را انتخاب کنید", fg="#468cd9", bg="#0f3253",font=("Lalezar-Regular", 20) )
    help2.place(x=880, y=200)
    help3 = tk.Label(help_window, text="بعد از انتخاب استان لیستی از شهر های همان استان برای شما باز خوهد شد شهر مورد نظر را از لیست جدید انتخاب کنید", fg="#468cd9", bg="#0f3253",font=("Lalezar-Regular", 20) )
    help3.place(x=390, y=300)
    help4 = tk.Label(help_window, text="همانند انتخاب شهر مبدا شهر مقصد را نیز انتخاب کنید", fg="#468cd9", bg="#0f3253",font=("Lalezar-Regular", 20) )
    help4.place(x=980, y=400)
    help5 = tk.Label(help_window, text="در نهایت بعد از کلیک دکمه تبدیل کوتاه ترین مسیر بین دو شهر به همراه مسافت را مشاهده خوهید کرد", fg="#468cd9", bg="#0f3253",font=("Lalezar-Regular", 20) )
    help5.place(x=550, y=500)
    tk.Button(help_window, text="بازگشت", bg="#1c4c81", font="Lalezar-Regular",command=lambda: [ help_window.destroy(), window.deiconify()]).place(x=720, y=700)

def open_information_windo():
    window.withdraw()
    info_window =tk.Toplevel()
    info_window.title("اطلاعات")
    info_window.geometry("2048x1024")
    info_window.configure(bg="#0f3253")
    info1 = tk.Label(info_window, fg="#468cd9", bg="#0f3253",font=("Lalezar-Regular", 20), text="این برنامه یه مسیریاب شهر های ایران است که کوتاه ترین مسیر را به همراه کمترین مسافت به شما تحویل می دهد")
    info1.place(x=250, y=100)
    info2 = tk.Label(info_window, fg="#468cd9", bg="#0f3253",font=("Lalezar-Regular", 20), text="در این برنامه 150 شهر مهم ایران به همراه همسایه های آنها و مختصات جغرافیایی وتقعی شهر ها قرار گرفته است")
    info2.place(x=280, y=200)
    info3 = tk.Label(info_window, fg="#468cd9", bg="#0f3253",font=("Lalezar-Regular", 20), text="اساس کار این برنامه الگوریتم ها حریصانه و ای استار است که به طور معمول در مسیریابی شهر ها استفاده میشود")
    info3.place(x=250, y=300)
    info4 = tk.Label(info_window, fg="#468cd9", bg="#0f3253",font=("Lalezar-Regular", 20), text="این الگوریتم ابتدا با توجه به مختصات شهر ها فاصله تقریبی را بدست آورده و سپس با مقایسه تک به تک شهر های")
    info4.place(x=270, y=400)
    info5 = tk.Label(info_window, fg="#468cd9", bg="#0f3253",font=("Lalezar-Regular", 20), text=" موجود در مسیر آن فاصله تقریبی کوتاه ترین مسیر را به صورت حریصانه انتخاب میکند و در نهایت به هدف می رسد")
    info5.place(x=270, y=500)
    info6 = tk.Label(info_window, fg="#468cd9", bg="#0f3253",font=("Lalezar-Regular", 20), text="amin.safari.qaz@gmail.com")
    info6.place(x=600, y=630)
    tk.Button(info_window, text="بازگشت", bg="#1c4c81", font="Lalezar-Regular",command=lambda: [ info_window.destroy(), window.deiconify()]).place(x=720, y=700)

def open_main_window():
         
    cities = {
        "تهران": {
            "coords": (51.4, 35.7),
            "neighbors": {
                "کرج": 43,
                "رامسر": 219,
                "ری": 22,
                "فردیس": 43,
                "چالوس": 142,
                "دماوند": 78,}
        },
        "قزوین": {
            "coords": (50.01, 36.15),
            "neighbors": {
                "آبیک": 61,
                "همدان": 240,
                "تاکستان": 44,
                "ساوه": 156,
                "رشت": 174,
                "لوشان": 85,
                "بوئین زهرا": 61,}
        },
        "کرج": {
            "coords": (50.57, 35.48),
            "neighbors": {
                "تهران": 43,
                "هشتگرد": 38,
                "فردیس": 20,
                "ساوه": 142,}
        },
        "قم": {
            "coords": (50.56, 34.49),
            "neighbors": {
                "فردیس": 159,
                "کاشان": 110,
                "خمین": 167,
                "ساوه": 81,},
        },
        "سمنان": {
            "coords": (53.39, 35.57),
            "neighbors": {
                "دماوند": 155,
                "تهران": 288,
                "دامغان": 112,
                "ری": 211,
                "ورامین": 189, 
                "بابل": 196,
                "ساری": 196,
                "طبس": 646,
                "فیروزکوه": 78,
                },
        },
        "خوی": {
            "coords": (44.95, 38.54),
            "neighbors": {
                "جلفا": 82,
                "تبریز": 161,
                "ارومیه": 133,},
        },
        "تبریز": {
            "coords": (46.28, 38.07),
            "neighbors": {
                "جلفا": 135,
                "خوی": 161,
                "ارومیه": 144,
                "مراغه": 136,
                "مهاباد": 214,
                "مشگین شهر": 178,
                "سرعین": 202,
                "زنجان": 297,},
        },
        "مهاباد": {
            "coords": (45.72, 36.76),
            "neighbors": {
                "بانه": 167,
                "تبریز": 214,
                "ارومیه": 120,
                "مراغه": 111,
                "سنندج": 293,
                "مریوان": 243,
                "زنجان": 329,},
        },
        "ارومیه": {
            "coords": (45.07, 37.54),
            "neighbors": {
                "خوی": 133,
                "تبریز": 144,
                "جلفا": 216,
                "مراغه": 200,
                "مهاباد": 120,},
        },
        "جلفا": {
            "coords": (5.62, 38.93),
            "neighbors": {
                "خوی": 82,
                "ارومیه": 216,
                "تبریز": 135,
                "مشگین شهر": 311,},
        },
        "مشگین شهر": {
            "coords": (47.67, 38.39),
            "neighbors": {
                "جلفا": 311,
                "تبریز": 178,
                "اردبیل": 95,},
        },
        "اردبیل": {
            "coords": (48.2, 38.31),
            "neighbors": {
                "بندر انزلی": 240,
                "رشت": 262,
                "مشگین شهر": 95,
                "سرعین": 30,
                "آستارا": 81,},
        },
        "سرعین": {
            "coords": (48.07, 38.15),
            "neighbors": {
                "اردبیل": 30,
                "تبریز": 202,},
        },
        "مراغه": {
            "coords": (46.23, 37.38),
            "neighbors": {
                "تبریز": 136,
                "مهاباد": 111,
                "ارومیه": 200,},
        },
        "بانه": {
            "coords": (45.88, 35.99),
            "neighbors": {
                "مریوان": 141,
                "مهاباد": 167,},
        },
        "مریوان": {
            "coords": (46.17, 35.52),
            "neighbors": {
                "پاوه": 115,
                "سنندج": 117,
                "مهاباد": 243,
                "بانه": 141,},
        },
        "سنندج": {
            "coords": (46.99, 35.31),
            "neighbors": {
                "مریوان": 117,
                "مهاباد": 293,
                "زنجان": 283,
                "همدان": 174,
                "کرمانشاه": 134,
                "پاوه": 162,},
        },
        "پاوه": {
            "coords": (46.35, 35.04),
            "neighbors": {
                "مریوان": 115,
                "سنندج": 162,
                "کرمانشاه": 124,
                "ایلام": 249,
                "سر پل ذهاب": 159,},
        },
        "سر پل ذهاب": {
            "coords": (45.86, 34.45),
            "neighbors": {
                "پاوه": 159,
                "قصر شیرین": 29,
                "ایلام": 152,},
        },
        "قصر شیرین": {
            "coords": (45.57, 35.51),
            "neighbors": {
                "سر پل ذهاب": 29,
                "ایلام": 148,},
        },
        "کرمانشاه": {
            "coords": (47.07, 34.32),
            "neighbors": {
                "سنندج": 134,
                "پاوه": 122,
                "ایلام": 171,
                "سر پل ذهاب": 147,
                "دره شهر": 276,
                "خرم آباد": 193,},
        },
        "ایلام": {
            "coords": (46.41, 33.63),
            "neighbors": {
                "قصر شیرین": 148,
                "سر پل ذهاب": 152,
                "پاوه": 249,
                "کرمانشاه": 171,
                "دره شهر": 127,
                "مهران": 84,},
        },
        "دره شهر": {
            "coords": (47.38, 33.14),
            "neighbors": {
                "کرمانشاه": 276,
                "ایلام": 127,
                "دهلران": 143,
                "خرم آباد": 159,},
        },
        "مهران": {
            "coords": (46.16, 33.12),
            "neighbors": {
                "ایلام": 84,
                "دهلران": 123,},
        },
        "دهلران": {
            "coords": (47.26, 32.68),
            "neighbors": {
                "مهران": 123,
                "دره شهر": 143,
                "اندیمشک": 128,},
        },
        "زنجان": {
            "coords": (48.5, 36.68),
            "neighbors": {
                "تبریز": 297,
                "مهاباد": 329,
                "سنندج": 283,
                "سلطانیه": 44,},
        },
        "خرم آباد": {
            "coords": (48.33, 33.46),
            "neighbors": {
                "کرمانشاه": 193,
                "دره شهر": 159,
                "دزفول": 186,
                "الیگودرز": 151,
                "اندیمشک": 171, 
                "بروجرد": 90,
                "نهاوند": 136},
        },
        "اندیمشک": {
            "coords": (48.35, 32.46),
            "neighbors": {
                "دهلران": 128,
                "دزفول": 10,
                "خرم آباد": 171,
                "اهواز": 156,},
        },
        "اهواز": {
            "coords": (48.67, 31.31),
            "neighbors": {
                "اندیمشک": 156,
                "دزفول": 147,
                "دهدشت": 271,
                "گچساران": 249,
                "آبادان": 116, 
                "خرمشهر": 122,},
        },
        "دزفول": {
            "coords": (48.39, 32.38),
            "neighbors": {
                "اهواز": 147,
                "خرم آباد": 186,
                "اندیمشک": 10,
                "دهدشت": 374,
                "گچساران": 372,},
        },
        "آبادان": {
            "coords": (8.27, 30.36),
            "neighbors": {
                "اهواز": 116,
                "خرمشهر": 12,
                "گچساران": 293,
                "گناوه": 300,},
        },
        "خرمشهر": {
            "coords": (48.18, 30.42),
            "neighbors": {
                "آبادان": 12,
                "اهواز": 122,},
        },
        "بندر انزلی": {"coords": (49.47, 37.46),
            "neighbors": {
                "اردبیل": 240,
                "رشت": 39,
                "لاهیجان": 78,
                "آستارا": 148,},
        },
        "رشت": {
            "coords": (49.59, 37.27),
            "neighbors": {
                "لاهیجان": 44,
                "اردبیل": 262,
                "بندر انزلی": 39,
                "قزوین": 174,
                "رودبار": 65,},
        },
        "لاهیجان": {
            "coords": (50, 37.2),
            "neighbors": {
                "رشت": 44,
                "بندر انزلی": 78,
                "رامسر": 71,
                "لنگرود": 15,},
        },
        "تاکستان": {
            "coords": (49.69, 36.06),
            "neighbors": {
                "قزوین": 44,
                "ابهر": 52,
                "آوج": 77,},
        },
        "سلطانیه": {
            "coords": (48.79, 36.43),
            "neighbors": {
                "زنجان": 44,
                "ابهر": 54,},
        },
        "آبیک": {
            "coords": (50.54, 36.04),
            "neighbors": {
                "قزوین": 61,
                "هشتگرد": 19,},
        },
        "ابهر": {
            "coords": (49.22, 36.14),
            "neighbors": {
                "تاکستان": 52,
                "همدان": 216,  
                "سلطانیه": 54,},
        },
        "همدان": {
            "coords": (48.51, 34.79),
            "neighbors": {
                "قزوین": 240,
                "ابهر": 216,
                "سنندج": 174,
                "ساوه": 197,
                "ملایر": 87, 
                "نهاوند": 113,
                "آوج": 120,},
        },
        "ملایر": {
            "coords": (48.81, 34.30),
            "neighbors": {
                "همدان": 87,
                "نهاوند": 51,
                "بروجرد": 61,
                "خمین": 157,
                "اراک": 106, 
                "ساوه": 234,},
        },
        "نهاوند": {
            "coords": (48.36, 34.18),
            "neighbors": {
                "همدان": 113,
                "ملایر": 51,
                "بروجرد": 64,
                "خرم آباد": 136,},
        },
        "بروجرد": {
            "coords": (48.76, 3.89),
            "neighbors": {
                "نهاوند": 64,
                "خرم آباد": 90,
                "الیگودرز": 122,
                "ملایر": 61,},
        },
        "الیگودرز": {
            "coords": (49.69, 33.4),
            "neighbors": {
                "بروجرد": 122,
                "خرم آباد": 151,
                "خمین": 55,
                "اصفهان": 241,},
        },
        "دهدشت": {
            "coords": (50.56, 30.79),
            "neighbors": {
                "دزفول": 374,
                "اهواز": 271,
                "گچساران": 79,
                "یاسوج": 175,
                "فارسان": 379,},
        },
        "گچساران": {
            "coords": (50.79, 30.36),
            "neighbors": {
                "دهدشت": 79,
                "اهواز": 249,
                "گناوه": 133,
                "آبادان": 293,
                "یاسوج": 153,},
        },
        "گناوه": {
            "coords": (50.51, 29.58),
            "neighbors": {
                "گچساران": 133,
                "آبادان": 300,
                "بوشهر": 110,},
        },
        "رامسر": {
            "coords": (50.64, 36.92),
            "neighbors": {
                "لاهیجان": 71,
                "چالوس": 80,
                "تهران": 219,
                "رودسر": 45,},
        },
        "چالوس": {
            "coords": (5.42, 36.65),
            "neighbors": {
                "رامسر": 80,
                "تهران": 142,
                "آمل": 102,
                "بابلسر": 121,},
        },
        "هشتگرد": {
            "coords": (50.67, 35.96),
            "neighbors": {
                "آبیک": 19,
                "ساوه": 163,
                "کرج": 38,
                "فردیس": 49,},
        },
        "فردیس": {
            "coords": (50.97, 35.72),
            "neighbors": {
                "کرج": 20,
                "هشتگرد": 49,
                "ساوه": 128,
                "قم": 159,
                "ری": 57,
                "تهران": 43,},
        },
        "ری": {
            "coords": (51.43, 35.60),
            "neighbors": {
                "تهران": 22,
                "فردیس": 57,
                "ورامین": 40,
                "سمنان": 211,
                "دماوند": 75,},
        },
        "ورامین": {
            "coords": (51.64, 35.32),
            "neighbors": {
                "ری": 40,
                "دماوند": 104,
                "سمنان": 189,},
        },
        "ساوه": {
            "coords": (50.35, 35.02),
            "neighbors": {
                "هشتگرد": 163,
                "قزوین": 156,
                "همدان": 197,
                "ملایر": 234,
                "اراک": 157,
                "قم": 81,
                "فردیس": 128,
                "کرج": 142,
                "بوئین زهرا": 99,},
        },
        "اراک": {
            "coords": (49.70, 34.08),
            "neighbors": {
                "ساوه": 157,
                "ملایر": 106,
                "خمین": 70,},
        },
        "خمین": {
            "coords": (49.93, 33.67),
            "neighbors": {
                "ملایر": 157,
                "اراک": 70,
                "الیگودرز": 55,
                "قم": 167,
                "کاشان": 155,
                "شاهین شهر": 187,},
        },
        "کاشان": {
            "coords": (51.42, 33.99),
            "neighbors": {
                "قم": 110,
                "خمین": 155,
                "شاهین شهر": 188,
                "اصفهان": 202,
                "میبد": 331,},
        },
        "شاهین شهر": {
            "coords": (51.55, 32.86),
            "neighbors": {
                "خمین": 187,
                "الیگودرز": 241,
                "اصفهان": 29,
                "کاشان": 188,},
        },
        "اصفهان": {
            "coords": (51.66, 32.65),
            "neighbors": {
                "کاشان": 202,
                "شاهین شهر": 29,
                "الیگودرز": 241,
                "فولاد شهر": 36,
                "میبد": 267,},
        },
        "فولاد شهر": {
            "coords": (51.40, 32.48),
            "neighbors": {
                "اصفهان": 36,
                "شهرکرد": 67,
                "بروجن": 74,},
        },
        "شهرکرد": {
            "coords": (50.86, 32.74),
            "neighbors": {
                "فولاد شهر": 67,
                "بروجن": 63,
                "فارسان": 35,},
        },
        "فارسان": {
            "coords": (50.56, 32.25),
            "neighbors": {
                "دهدشت": 379,
                "شهرکرد": 35,
                "یاسوج": 275,},
        },
        "یاسوج": {
            "coords": (51.59, 30.66),
            "neighbors": {
                "دهدشت": 175,
                "فارسان": 275,
                "شهرکرد": 267,
                "بروجن": 208,
                "یزد": 380,
                "شیراز": 175,
                "بوشهر": 289,
                "گچساران": 153},
        },
        "بروجن": {
            "coords": (51.29, 31.96),
            "neighbors": {
                "شهرکرد": 63,
                "فولاد شهر": 67,
                "یاسوج": 208,},
        },
        "بوشهر": {
            "coords": (50.82, 28.91),
            "neighbors": {
                "گناوه": 110,
                "یاسوج": 289,
                "شیراز": 295,
                "کنگان": 201,},
        },
        "مرودشت": {
            "coords": (52.80, 29.87),
            "neighbors": {
                "یزد": 390,
                "جهرم": 255,
                "شیراز": 50,},
        },
        "کنگان": {
            "coords": (52.06, 27.84),
            "neighbors": {
                "کیش": 349,
                "شیراز": 201,
                "بوشهر": 340,
                "بندرعباس": 555,},
        },
        "شیراز": {
            "coords": (52.58, 29.59),
            "neighbors": {
                "جهرم": 183,
                "کنگان": 340,
                "بوشهر": 295,
                "یاسوج": 175,
                "مرودشت": 50,},
        },
        "بابلسر": {
            "coords": (52.65, 36.7),
            "neighbors": {
                "ساری": 50,
                "بابل": 21,
                "آمل": 47,
                "چالوس": 121,},
        },
        "آمل": {
            "coords": (52.34, 36.47),
            "neighbors": {
                "چالوس": 102,
                "بابل": 31,
                "تهران": 190,
                "بابلسر": 47,},
        },
        "بابل": {
            "coords": (52.67, 36.53),
            "neighbors": {
                "آمل": 31,
                "بابلسر": 21,
                "ساری": 40,
                "سمنان": 196,
                "قائم شهر": 19,
                },
        },
        "دماوند": {
            "coords": (52.05, 35.7),
            "neighbors": {
                "تهران": 78,
                "ری": 75,
                "ورامین": 104,
                "سمنان": 155,
                "فیروزکوه": 78,
                },
        },
        "ساری": {
            "coords": (53.05, 36.56),
            "neighbors": {
                "بابل": 40,
                "بابلسر": 50,
                "بندر ترکمن": 108,
                "گرگان": 131,
                "سمنان": 196,
                "قائم شهر": 22,
                },
        },
        "بندر ترکمن": {
            "coords": (54.06, 36.89),
            "neighbors": {
                "ساری": 108,
                "گرگان": 37,
                "گنبد کاووس": 121,},
        },
        "اردکان": {
            "coords": (54, 32.3),
            "neighbors": {
                "دامغان": 500,
                "میبد": 8,},
        },
        "میبد": {
            "coords": (54, 32.24),
            "neighbors": {
                "اصفهان": 267,
                "کاشان": 331,
                "اردکان": 8,
                "یزد": 54,},
        },
        "یزد": {
            "coords": (54.35, 31.89),
            "neighbors": {
                "میبد": 54,
                "یاسوج": 380,
                "مرودشت": 390,
                "سیرجان": 351,
                "رفسنجان": 250,},
        },
        "جهرم": {
            "coords": (53.57, 28.51),
            "neighbors": {
                "شیراز": 183,
                "مرودشت": 205,
                "کیش": 432,
                "بندرعباس": 403,
                "سیرجان": 292,},
        },
        "بندرعباس": {
            "coords": (56.28, 27.19),
            "neighbors": {
                "کیش": 359,
                "قشم": 32,
                "میناب": 107,
                "بم": 408,
                "جهرم": 403,
                "سیرجان": 308,},
        },
        "کیش": {
            "coords": (53.98, 26.53),
            "neighbors": {
                "کنگان": 349,
                "جهرم": 432,
                "بندرعباس": 359,
                "قشم": 340,},
        },
        "قشم": {
            "coords": (55.9, 27.07),
            "neighbors": {
                "بندرعباس": 32,
                "کیش": 340,},
        },
        "میناب": {
            "coords": (57.06, 27.113),
            "neighbors": {
                "بندرعباس": 107,
                "بم": 373,
                "چابهار": 560,},
        },
        "سیرجان": {
            "coords": (55.68, 29.44),
            "neighbors": {
                "یزد": 351,
                "رفسنجان": 145,
                "جهرم": 392,
                "بندرعباس": 308,},
        },
        "رفسنجان": {
            "coords": (55.98, 30.4),
            "neighbors": {
                "کرمان": 118,
                "یزد": 250,
                "سیرجان": 145,},
        },
        "گرگان": {
            "coords": (54.43, 36.84),
            "neighbors": {
                "بندر ترکمن": 37,
                "ساری": 131,
                "شاهرود": 124,
                "گنبد کاووس": 94,},
        },
        "دامغان": {
            "coords": (54.33, 36.16),
            "neighbors": {
                "سمنان": 112,
                "شاهرود": 68,
                "اردکان": 500,},
        },
        "گنبد کاووس": {
            "coords": (55.16, 37.25),
            "neighbors": {
                "بندر ترکمن": 121,
                "گرگان": 94,
                "شاهرود": 144,
                "اسفراین": 271,
                "بجنورد": 221,},
        },
        "شاهرود": {
            "coords": (54.96, 36.1),
            "neighbors": {
                "گنبد کاووس": 144,
                "گرگان": 124,
                "دامغان": 68,
                "سبزوار": 254,},
        },
        "کرمان": {
            "coords": (57.08, 30.28),
            "neighbors": {
                "رفسنجان": 118,
                "بم": 193,
                "طبس": 514,
                "بیرجند": 570,},
        },
        "بجنورد": {
            "coords": (57.32, 37.47),
            "neighbors": {
                "گنبد کاووس": 221,
                "شیروان": 63,
                "اسفراین": 68,},
        },
        "اسفراین": {
            "coords": (57.5, 37.07),
            "neighbors": {
                "گنبد کاووس": 271,
                "بجنورد": 68,
                "مشهد": 290,
                "سبزوار": 111,},
        },
        "شیروان": {
            "coords": (57.93, 37.39),
            "neighbors": {
                "بجنورد": 63,
                "مشهد": 200,},
        },
        "سبزوار": {
            "coords": (57.66, 36.21),
            "neighbors": {
                "اسفراین": 111,
                "شاهرود": 254,
                "طبس": 400,
                "نیشابور": 117,},
        },
        "نیشابور": {
            "coords": (58.79, 36.21),
            "neighbors": {
                "سبزوار": 117,
                "تربت حیدریه": 180,
                "مشهد": 126,},
        },
        "طبس": {
            "coords": (56.92, 33.59),
            "neighbors": {
                "سمنان": 646,
                "سبزوار": 400,
                "تربت حیدریه": 395,
                "قائن": 323,
                "کرمان": 514,},
        },
        "مشهد": {
            "coords": (59.6, 36.29),
            "neighbors": {
                "شیروان": 200,
                "نیشابور": 126,
                "اسفراین": 290,
                "تربت حیدریه": 150,},
        },
        "بم": {
            "coords": (58.35, 29.09),
            "neighbors": {
                "کرمان": 193,
                "بندرعباس": 408,
                "زاهدان": 322,
                "میناب": 373},
        },
        "بیرجند": {
            "coords": (59.21, 32.87),
            "neighbors": {
                "کرمان": 570,
                "قائن": 108,
                "زابل": 361,
                "زاهدان": 457,},
        },
        "تربت حیدریه": {
            "coords": (59.22, 35.28),
            "neighbors": {
                "طبس": 397,
                "نیشابور": 180,
                "مشهد": 150,
                "قائن": 320,},
        },
        "قائن": {
            "coords": (59.17, 33.73),
            "neighbors": {
                "طبس": 323,
                "تربت حیدریه": 230,
                "بیرجند": 108,},
        },
        "زابل": {
            "coords": (61.9, 31.03),
            "neighbors": {
                "بیرجند": 361,
                "زاهدان": 213,},
        },
        "زاهدان": {
            "coords": (60.86, 29.48),
            "neighbors": {
                "زابل": 213,
                "بیرجند": 457,
                "بم": 322,
                "چابهار": 650,},
        },
        "چابهار": {
            "coords": (60.64, 25.29),
            "neighbors": {
                "زاهدان": 650,
                "میناب": 560,},
        },
        "آوج": {
            "coords": (49.13, 35.34),
            "neighbors": {
                "تاکستان": 77,
                "همدان": 120,
                "بوئین زهرا": 104,},
        },
        "آستارا": {
            "coords": (48.52, 38.25),
            "neighbors": {
                "اردبیل": 81,
                "بندر انزلی": 148,},
        },
        "لنگرود": {
            "coords": (50.15, 37.18),
            "neighbors": {
                "لاهیجان": 15,
                "رودسر": 15,},
        },
        "رودبار": {
            "coords": (49.24, 36.48),
            "neighbors": {
                "رشت": 65,
                "منجیل": 11,},
        },
        "رودسر": {
            "coords": (50.28, 37.13),
            "neighbors": {
                "لنگرود": 15,
                "رامسر": 45,},
        },
        "لوشان": {
            "coords": (49.51, 36.62),
            "neighbors": {
                "قزوین": 85,
                "منجیل": 20,},
        },
        "منجیل": {
            "coords": (49.41, 36.73),
            "neighbors": {
                "لوشان": 20,
                "رودبار": 11,},
        },
        "فیروزکوه": {
            "coords": (52.46, 35.28),
            "neighbors": {
                "دماوند": 78,
                "سمنان": 78,
                "قائم شهر": 105,
                },
        },
        "قائم شهر": {
            "coords": (52.51, 36.27),
            "neighbors": {
                "فیروزکوه": 105,
                "بابل": 19,
                "ساری": 22,
                },
        },
        "بوئین زهرا": {
            "coords": (50.05, 35.76),
            "neighbors": {
                "قزوین": 61,
                "آوج": 104,
                "ساوه": 99,
                },
        },
    }
    
    shahr = {'آذربایجان شرقی': ['تبریز', 'مراغه','جلفا'], 'آذربایجان غربی': ['ارومیه','خوی', 'مهاباد'], 'اردبیل': ['اردبیل', 'سرعین', 'مشکین شهر'], 'اصفهان': ['اصفهان', 'کاشان','شاهین شهر','فولاد شهر'],
            'البرز': ['کرج', 'فردیس', 'هشتگرد'], 'ایلام': ['ایلام','دره شهر','مهران','دهلران'], 'بوشهر': ['بوشهر', 'گناوه', 'کنگان'], 'تهران': ['تهران', 'ری', 'ورامین', 'دماوند', 'فیروزکوه'],
            'چهارمحال بختیاری': ['یاسوج','فارسان','بروجن '], 'خراسان جنوبی': ['بیرجند', 'قائن', 'تربت حیدریه','طبس'], 'خراسان رضوی': ['مشهد', 'سبزوار', 'نیشابور'], 'سمنان': ['سمنان', 'دامغان', 'شاهرود'],
            'خراسان شمالی': ['بروجرد', 'شیروان', 'اسفراین'], 'خوزستان': ['اهواز', 'آبادان', 'خرمشهر', 'دزفول', 'اندیمشک'], 'زنجان': ['زنجان','ابهر', 'سلطانیه'],
            'سیستان و بلوچستان': ['زاهدان', 'زابل', 'چابهار'], 'فارس': ['شیراز', 'جهرم', 'مرودشت'], 'قزوین': ['قزوین', 'تاکستان', 'آبیک','آوج', 'بوئین زهرا '], 'قم': ['قم'],
            'کردستان': ['سنندج', 'مریوان', 'بانه'], 'کرمان': ['کرمان', 'رفسنجان', 'سیرجان'], 'کرمانشاه': ['کرمانشاه', 'سرپل ذهاب', 'قصر شیرین','پاوه'],
            'کهگیلویه و بویراحمد': ['شهرکرد','دهدشت','گچساران'], 'گلستان': ['گرگان', 'بندر ترکمن', 'گنبد کاووس'], 'گیلان': ['رشت', 'بندر انزلی', 'لاهیجان', 'لنگرود', 'رودبار', 'رودسر', 'منجیل', 'لوشان'],
            'لرستان': ['خرم آباد','الیگودرز','بروجرد'], 'مازندران': ['ساری', 'چالوس', 'رامسر','بابلسر','بابل','آمل', 'قائم شهر'], 'مرکزی': ['اراک', 'ساوه', 'خمین'], 'هرمزگان': ['بندرعباس', 'میناب', 'قشم', 'کیش'],
            'همدان': ['همدان', 'ملایر', 'نهاوند'], 'یزد': ['یزد', 'میبد', 'اردکان']
            }
    def heuristic(city1, citi2):
        x1, y1 = cities[city1]["coords"]
        x2, y2 = cities[citi2]["coords"]
        return ((x1 - x2)**2 + (y1 - y2)**2)**0.5

    def a_star(start, end):
        open_set = []
        heapq.heappush(open_set, (0, start))

        came_from = {}
        g_score = {city:float('inf') for city in cities}
        g_score[start] = 0

        f_score ={city:float('inf') for city in cities}
        f_score[start] = heuristic(start, end)

        while open_set:
            current = heapq.heappop(open_set)[1]
            if current == end:
                path = [current]
                while current in came_from:
                    current = came_from[current]
                    path.append(current)
                path.reverse()
                return path, g_score[end]
            for neighbor, distance in cities[current]["neighbors"].items():
                tentative_g_score = g_score[current] + distance
                if tentative_g_score <g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    f_score[neighbor] = tentative_g_score + heuristic(neighbor, end)
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))
        return None, float('inf')


    def update_start(event):
        selected_province = entry1.get()
        cities = shahr.get(selected_province, [])
        entry2['values'] = cities
        entry2.set('')


    def update_end(event):
        selected_province = entry3.get()
        city_list = shahr.get(selected_province, [])
        entry4['values'] = list(city_list)
        entry4.set('')

    def clear_fileds():
        entry1.set('')
        entry2.set('')
        entry3.set('')
        entry4.set('')


    def show_result():
        start = entry2.get()
        end = entry4.get()
        if start not in cities or end not in cities:
            messagebox.showerror("خطا","اطلاعات یک از شهر ها در نقشه موجود نیست")
            return
        if not start or not end:
            messagebox.showerror("خطا","خطا!لطفا مبدا و مقصد را انتخاب کنید")
            return
        path, cost = a_star(start, end)
        if path:
            result_window = tk.Toplevel()
            result_window.title("نتیجه مسیر")
            result_window.geometry("2048x1024")
            result_window.configure(bg="#0a1f35")
            title = tk.Label(result_window, text="مسیر یافت شد", font=("Lalezar-Reghlar", 20),bg="#0a1f35", fg="#1c4c81")
            title.pack(pady=20)
            result_text = f"""مبدا: {start} \nمقصد: {end} \n مسیر: {'=>'.join(path)} \n فاصله: {cost} کیلومتر"""
            result_lable = tk.Label(result_window, text=result_text, font=("Lalezar-Reghlar", 16), fg="#1c4c81", bg="#0a1f35", justify="right")
            result_lable.pack(pady=10)
            tk.Button(result_window, text="بستن", bg="#1c4c81", width=20, command=result_window.destroy).pack(pady=20)
        else:
            messagebox.showwarning("خطا","هیچ مسیری بین این دوتا شهر پیدا نشد")

    window.withdraw()
    main_window = tk.Toplevel()
    main_window.title("مسیریابی")
    main_window.configure(bg="#0a1f35")
    main_window.geometry("2048x1024")
    main_labal = tk.Label(main_window, text="شهر مبدا و مقصد را وارد کنید تا حداقل مسافت و شهر های سر راه را مشاهده کنید",fg="#1c4c81", font=("Lalezar-Regular", 20), bg="#0a1f35")
    main_labal.place(x=400, y=10)

    
    labal_entry1 = tk.Label(main_window, text="استان مبدا", font=("Lalezar-Regular", 20), fg="#1c4c81", bg="#0a1f35" )
    labal_entry1.place(x=950, y=100)

    entry1 = ttk.Combobox(main_window, font=("Lalezar-Regular", 20), width=25, values=list(shahr.keys()))
    entry1.place(x=550, y=100)
    entry1.bind("<<ComboboxSelected>>", update_start)

    labal_entry2 = tk.Label(main_window, text="شهر مبدا", font=("Lalezar-Regular", 20) , fg="#1c4c81", bg="#0a1f35")
    labal_entry2.place(x=950, y=200)

    entry2 = ttk.Combobox(main_window, font=("Lalezar-Regular", 20), width=25)
    entry2.place(x=550, y=200)

    start = entry2.get()

    labal_entry3 = tk.Label(main_window, text="استان مقصد", font=("Lalezar-Regular", 20), fg="#1c4c81", bg="#0a1f35")
    labal_entry3.place(x=950, y=300)

    entry3 = ttk.Combobox(main_window, font=("Lalezar-Regular", 20), width=25, values=list(shahr.keys()))
    entry3.place(x=550, y=300)
    entry3.bind("<<ComboboxSelected>>", update_end)

    labal_entry4 = tk.Label(main_window, text="شهر مقصد", font=("Lalezar-Regular", 20), fg="#1c4c81", bg="#0a1f35")
    labal_entry4.place(x=950, y=400)

    entry4 = ttk.Combobox(main_window, font=("Lalezar-Regular", 20), width=25)
    entry4.place(x=550, y=400)

    end = entry4.get()
    buttom = tk.Button(main_window, bg="#1c4c81", text="تبدیل", width=43 ,font="Lalezar-Regular", command=show_result)
    buttom.place(x=550, y=470)
    tk.Button(main_window, text="بازگشت", width=20  ,bg="#1c4c81", font="Lalezar-Regular", command=lambda: [ main_window.destroy(), window.deiconify()]).place(x=550, y=530)
    tk.Button(main_window, text="ریست", width=20, bg="#1c4c81", font="Lalezar-Regular", command=clear_fileds).place(x=760, y=530)


tk.Button(window, text="راهنما", bg="#123357", font="Lalezar-Regular", width=30, command=open_help_window).place(x=250, y=500)
tk.Button(window, text="شروع", bg="#123357", font="Lalezar-Regular",  width=30, command=open_main_window).place(x=650, y=500)
tk.Button(window, text="اطلاعات", bg="#123357", font="Lalezar-Regular", width=30, command=open_information_windo).place(x=1050, y=500)
tk.Button(window, text="خروج", bg="#123357", font="Lalezar-Regular",  width=119, command=window.destroy).place(x=250, y=600)

window.mainloop()