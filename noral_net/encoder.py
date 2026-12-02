class Encoder:                             # تعریف کلاس پایه Encoder برای ساخت شیءهای انکودر
    def __init__(self):                    # سازنده کلاس؛ وقتی Encoder() ساخته شود، خودکار اجرا می‌شود
        # pass                               # فعلاً مقداردهی خاصی انجام نمی‌دهد و رد می‌شود
        #use config value here 
        self.name = 23
    def __getitem__(self, key):            # متد خاص برای دسترسی با براکت مثل obj[key]
        return "marco"                     # فعلاً چیزی برنمی‌گرداند و رد می‌شود
        


class Encoder_child(Encoder):              # تعریف زیرکلاس Encoder_child که از Encoder ارث می‌برد
    def __getitem__(self, key):            # بازنویسی (override) متد __getitem__ مخصوص کلاس فرزند
        return "polo"                               # فعلاً رفتار اختصاصی خاصی ندارد و رد می‌شود

if __name__ == "__main__":
    temp = Encoder()
    print(temp[0])

    print(Encoder_child()[0])

class SimpleEncoder:  # تعریف کلاس SimpleEncoder برای مقیاس‌دهی ساده مقادیر
    def __init__(self, scale: float = 1.0) -> None:  # مقداردهی اولیه ضریب مقیاس scale با پیش‌فرض 1.0
        self.scale = scale  # ذخیره ضریب مقیاس روی نمونه ساخته شده

    def encode_list(self, values: list[float]) -> list[float]:  # تبدیل لیست ورودی به لیست مقیاس‌شده
        encoded = []  # ایجاد لیست خالی برای نگهداری خروجی
        for v in values:  # پیمایش تک‌تک مقادیر ورودی
            if v < 0:  # اگر عدد منفی بود
                encoded.append(0.0)  # مقدار نامعتبر منفی را به صفر تبدیل کن
            else:  # در غیر این صورت
                encoded.append(v * self.scale)  # عدد را در ضریب مقیاس ضرب کن
        return encoded  # برگرداندن لیست نهایی