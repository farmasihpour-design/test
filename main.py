# how to import status from neue+ral network library
from noral_net import statuss


# how to import encoder from neue+ral network library
from noral_net import encoder

def main():                              # تعریف تابع اصلی برنامه؛ همه کارهای اصلی اینجا جمع می‌شوند
    statuss()                            # صدا زدن تابع statuss  تا پیام وضعیت چاپ شود

    enc = encoder.Encoder()              # ساخت یک نمونه (شیء) از کلاس Encoder و ذخیره در متغیر enc
    child = encoder.Encoder_child()      # ساخت یک نمونه از کلاس فرزند Encoder_child و ذخیره در child

    print(enc)                           # چاپ اطلاعات شیء enc  خروجی
    print(child)                         # چاپ اطلاعات شیء child در خروجی


if __name__ == "__main__":                # شرط بررسی اینکه آیا فایل مستقیماً اجرا شده یا ایمپورت شده است
    main()                               # اگر مستقیم اجرا شده باشد، تابع main() را راه می‌اندازد



from sphere_v1 import calculate_sphere_properties  # وارد کردن تابع محاسبه خواص کره از فایل sphere_v1.py
from utils.config import is_radius_valid, load_config  # وارد کردن توابع خواندن و بررسی شعاع از utils/config.py


def main() -> None:  # تعریف تابع اصلی برنامه بدون مقدار بازگشتی
    cfg = load_config("config.yaml")  # خواندن فایل config.yaml و تبدیل آن به دیکشنری cfg

    if not is_radius_valid(cfg):  # بررسی نامعتبر بودن شعاع (صفر یا منفی بودن)
        print("Invalid radius in config.yaml. Calculation stopped.")  # چاپ پیام خطا و توقف ادامه کار
        return  # خروج زودهنگام از تابع main

    sphere_cfg = cfg.get("sphere", {})  # گرفتن بخش sphere از دیکشنری کانفیگ با مقدار پیش‌فرض دیکشنری خالی
    radius = sphere_cfg.get("radius", 1.0)  # خواندن شعاع از بخش sphere با مقدار پیش‌فرض 1.0
    props = calculate_sphere_properties(radius)  # محاسبه قطر، محیط، مساحت و حجم برای شعاع معتبر

    print(f"Radius: {props['radius']}")  # چاپ شعاع کره از دیکشنری خروجی
    print(f"Diameter: {props['diameter']:.2f}")  # چاپ قطر با دو رقم اعشار
    print(f"Circumference: {props['circumference']:.2f}")  # چاپ محیط دایره بزرگ با دو رقم اعشار
    print(f"Surface area: {props['surface_area']:.2f}")  # چاپ مساحت سطح کره با دو رقم اعشار
    print(f"Volume: {props['volume']:.2f}")  # چاپ حجم کره با دو رقم اعشار


if __name__ == "__main__":  # بررسی اینکه آیا این فایل مستقیماً اجرا شده است یا نه
    main()  # اجرای تابع main هنگام اجرای مستقیم فایل

from noral_net import SimpleEncoder  # وارد کردن کلاس SimpleEncoder از پکیج noral_net
from sphere_v1 import calculate_sphere_properties  # وارد کردن تابع محاسبه کره از فایل sphere_v1.py
from utils.config import is_radius_valid, load_config  # وارد کردن توابع خواندن و بررسی کانفیگ