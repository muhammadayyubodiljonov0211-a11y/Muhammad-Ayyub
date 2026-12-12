# Son topish o'yini
# Kompyuter 1 dan 100 gacha bitta son o'ylaydi.
# Siz uni topishingiz kerak. Har safar kompyuter
# "kattaroq" yoki "kichikroq" deb yordam beradi.

# "random" - tasodifiy son olish uchun Pythonning tayyor kutubxonasi
import random


def oyin():
    # 1 dan 100 gacha tasodifiy son tanlaymiz va uni "sir" deb saqlaymiz
    sir = random.randint(1, 100)

    # Nechta urinish qilinganini sanash uchun hisoblagich
    urinishlar = 0

    print("Salom! Men 1 dan 100 gacha bitta son o'yladim.")
    print("Qani, topib ko'ring!")

    # "while True" - to'g'ri javob topilmaguncha takrorlanadigan sikl
    while True:
        # input() foydalanuvchi yozgan matnni oladi
        javob = input("Sizning taxminingiz: ")

        # Agar foydalanuvchi son emas, harf yozsa, xato bermaslik uchun tekshiramiz
        if not javob.isdigit():
            print("Iltimos, faqat son yozing.")
            continue  # siklning boshiga qaytamiz

        # Matnni songa aylantiramiz
        taxmin = int(javob)
        urinishlar += 1  # urinishlar sonini bittaga oshiramiz

        # Taxminni sir son bilan solishtiramiz
        if taxmin < sir:
            print("Kattaroq son ayting.")
        elif taxmin > sir:
            print("Kichikroq son ayting.")
        else:
            print(f"Barakalla! To'g'ri topdingiz: {sir}")
            print(f"Siz {urinishlar} ta urinishda topdingiz.")
            break  # sikldan chiqamiz, o'yin tugadi


# Bu qator fayl to'g'ridan-to'g'ri ishga tushirilganda o'yinni boshlaydi
if __name__ == "__main__":
    oyin()
