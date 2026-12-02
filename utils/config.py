radius = 3.0  # تعریف متغیر شعاع با مقدار اعشاری 3.0
is_valid = radius > 0  # بررسی بزرگ‌تر بودن شعاع از صفر و ذخیره نتیجه درست/غلط
print(is_valid)  # چاپ نتیجه بررسی در خروجی

from pathlib import Path  # وارد کردن Path برای کار با مسیر فایل‌ها
import yaml  # وارد کردن کتابخانه PyYAML برای خواندن فایل‌های YAML


def load_config(config_path: str = "config.yaml") -> dict:  # تعریف تابع خواندن فایل کانفیگ با مسیر پیش‌فرض config.yaml
    path = Path(config_path)  # تبدیل مسیر متنی به شیء Path
    if not path.exists():  # بررسی اینکه آیا فایل کانفیگ وجود دارد یا خیر
        raise FileNotFoundError(f"Config file not found: {path.resolve()}")  # ایجاد خطا در صورت پیدا نشدن فایل

    with path.open("r", encoding="utf-8") as file:  # باز کردن فایل به صورت متنی و با کدگذاری UTF-8
        data = yaml.safe_load(file)  # تبدیل محتوای YAML به دیکشنری پایتون

    return data or {}  # برگرداندن دیکشنری خوانده‌شده یا دیکشنری خالی اگر فایل خالی باشد


def is_radius_valid(cfg: dict) -> bool:  # تعریف تابع بررسی معتبر بودن شعاع در کانفیگ
    sphere = cfg.get("sphere", {})  # گرفتن بخش sphere از دیکشنری کانفیگ (در صورت نبودن، دیکشنری خالی)
    radius = sphere.get("radius", 1.0)  # خواندن مقدار radius با مقدار پیش‌فرض 1.0

    if radius > 0:  # بررسی اینکه شعاع بزرگ‌تر از صفر باشد
        return True  # برگرداندن True اگر شعاع مثبت باشد
    else:  # حالتی که شعاع صفر یا منفی باشد
        return False  # برگرداندن False اگر شعاع نامعتبر باشد