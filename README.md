# mashq1_polimorf
# 📚 Kutubxona Tizimi

Kutubxona kitoblarini boshqarish uchun oddiy dastur.

## Nima qiladi?

- Kitob ma'lumotlarini saqlaydi
- Oddiy foydalanuvchi faqat kitob nomi va muallifini ko'radi
- Admin kitobni berishi va qaytarib olishi mumkin

## Ishlatish

### Kitob yaratish
```python
kitob = Kitob("O'tkan kunlar", "Abdulla Qodiriy", 400)
```

### Oddiy foydalanuvchi
```python
print(kitob.title)    # Kitob nomi
print(kitob.author)   # Muallif
```

### Admin (parol: admin123)
```python
kitob.admin_berish("admin123")           # Kitobni berish
kitob.admin_qaytarib_olish("admin123")   # Qaytarib olish
kitob.admin_holat("admin123")            # To'liq ma'lumot
```

## Nimalar ishlatilgan?

- **Inkapsulyatsiya** - Ma'lumotlarni yashirish
- **Property** - Faqat o'qish uchun
- **Metodlar** - Admin funksiyalari

---

O'quv maqsadida yaratilgan loyiha.
