import math  # وارد کردن ماژول استاندارد ریاضی برای استفاده از عدد پی (math.pi)


def calculate_sphere_properties(radius: float) -> dict[str, float]:  # تعریف تابع محاسبه ویژگی‌های کره با ورودی شعاع
    if radius <= 0:  # بررسی اینکه شعاع صفر یا منفی نباشد
        raise ValueError(f"Radius must be positive, got {radius}")  # ایجاد خطای مقدار نامعتبر در صورت منفی یا صفر بودن شعاع

    diameter = 2 * radius  # محاسبه قطر کره (دو برابر شعاع)
    circumference = 2 * math.pi * radius  # محاسبه محیط دایره بزرگ کره
    surface_area = 4 * math.pi * (radius ** 2)  # محاسبه مساحت سطح کره
    volume = (4 / 3) * math.pi * (radius ** 3)  # محاسبه حجم کره

    return {  # برگرداندن نتایج محاسبات در قالب یک دیکشنری
        "radius": radius,  # ذخیره مقدار شعاع زیر کلید radius
        "diameter": diameter,  # ذخیره مقدار قطر زیر کلید diameter
        "circumference": circumference,  # ذخیره مقدار محیط زیر کلید circumference
        "surface_area": surface_area,  # ذخیره مقدار مساحت سطح زیر کلید surface_area
        "volume": volume,  # ذخیره مقدار حجم زیر کلید volume
    }