class Kitob:
    def __init__(self, title, author, pages):
        self.__title = title
        self.__author = author
        self.__pages = pages
        self.__is_available = True
    
    # Oddiy foydalanuvchilar uchun faqat o'qish mumkin
    @property
    def title(self):
        """Kitob nomini qaytaradi"""
        return self.__title
    
    @property
    def author(self):
        """Muallif nomini qaytaradi"""
        return self.__author
    
    # Admin uchun metodlar
    def admin_berish(self, admin_parol):
        """Faqat admin kitobni bera oladi"""
        if admin_parol == "admin123":
            if self.__is_available:
                self.__is_available = False
                return f"'{self.__title}' kitobi berildi"
            else:
                return "Bu kitob allaqachon olingan"
        else:
            return "Xato! Siz admin emassiz"
    
    def admin_qaytarib_olish(self, admin_parol):
        """Faqat admin kitobni qaytarib ola oladi"""
        if admin_parol == "admin123":
            if not self.__is_available:
                self.__is_available = True
                return f"'{self.__title}' kitobi qaytarib olindi"
            else:
                return "Bu kitob allaqachon kutubxonada"
        else:
            return "Xato! Siz admin emassiz"
    
    def admin_holat(self, admin_parol):
        """Faqat admin kitob holatini ko'ra oladi"""
        if admin_parol == "admin123":
            holat = "Mavjud" if self.__is_available else "Olingan"
            return f"Kitob: {self.__title}\nMuallif: {self.__author}\nSahifalar: {self.__pages}\nHolat: {holat}"
        else:
            return "Xato! Siz admin emassiz"


# Test qilish
print("=== KUTUBXONA TIZIMI ===\n")

# Kitob yaratish
kitob1 = Kitob("O'tkan kunlar", "Abdulla Qodiriy", 400)
kitob2 = Kitob("Mehrobdan chayon", "Abdulla Qahhor", 250)

print("--- Oddiy foydalanuvchi ---")
print(f"Kitob nomi: {kitob1.title}")
print(f"Muallif: {kitob1.author}")
print()


print("--- Admin amaliyotlari ---")
print(kitob1.admin_holat("admin123"))
print()

print(kitob1.admin_berish("admin123"))
print()

print(kitob1.admin_berish("admin123"))
print()

print(kitob1.admin_qaytarib_olish("admin123"))
print()

print("--- Noto'g'ri parol ---")
print(kitob1.admin_berish("12345"))
print()


print("--- Ikkinchi kitob ---")
print(f"Kitob: {kitob2.title}, Muallif: {kitob2.author}")
print(kitob2.admin_holat("admin123"))
