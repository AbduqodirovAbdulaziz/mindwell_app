import os
import django

# Django muhitini sozlash
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from api.models import PsychTest, TestQuestion, TestOption, Meditation, Badge, Journal
from django.contrib.auth import get_user_model

User = get_user_model()


def populate():
    print("Ma'lumotlarni qo'shish boshlandi...")

    # 1. Meditatsiyalar
    meditations_data = [
        {
            "id": "m1",
            "title": "Nafas Olish Meditatsiyasi",
            "description": "Chuqur nafas olish texnikasi bilan stressni kamaytiring",
            "duration": 5,
            "difficulty": "Boshlang'ich",
            "rating": 4.8,
            "users_count": 523,
            "color1": "0xFF9C27B0",
            "color2": "0xFF7B68EE",
            "icon": "🌬️",
            "category": "Nafas",
        },
        {
            "id": "m2",
            "title": "Tinchlik Meditatsiyasi",
            "description": "Ichki tinchlikni topish uchun yo'naltirilgan meditatsiya",
            "duration": 10,
            "difficulty": "O'rta",
            "rating": 4.9,
            "users_count": 892,
            "color1": "0xFF5B9BD5",
            "color2": "0xFF4A90E2",
            "icon": "🧘",
            "category": "Tinchlik",
        },
        {
            "id": "m3",
            "title": "Uyqu Meditatsiyasi",
            "description": "Yaxshi uyqu uchun rahatlanish mashqlari",
            "duration": 15,
            "difficulty": "Boshlang'ich",
            "rating": 4.7,
            "users_count": 1205,
            "color1": "0xFF3F51B5",
            "color2": "0xFF303F9F",
            "icon": "🌙",
            "category": "Uyqu",
        },
        {
            "id": "m4",
            "title": "Stressni Boshqarish",
            "description": "Kundalik stress bilan kurashish texnikalari",
            "duration": 8,
            "difficulty": "O'rta",
            "rating": 4.6,
            "users_count": 678,
            "color1": "0xFF81C784",
            "color2": "0xFF66BB6A",
            "icon": "🌿",
            "category": "Stress",
        },
        {
            "id": "m5",
            "title": "Diqqat Meditatsiyasi",
            "description": "Konsentratsiya va diqqatni oshirish mashqlari",
            "duration": 12,
            "difficulty": "Yuqori",
            "rating": 4.5,
            "users_count": 456,
            "color1": "0xFFFF9800",
            "color2": "0xFFF57C00",
            "icon": "🎯",
            "category": "Diqqat",
        },
        {
            "id": "m6",
            "title": "Ertalabki Energiya",
            "description": "Kun boshida energiya va motivatsiya olish",
            "duration": 7,
            "difficulty": "Boshlang'ich",
            "rating": 4.8,
            "users_count": 734,
            "color1": "0xFFE91E63",
            "color2": "0xFFC2185B",
            "icon": "☀️",
            "category": "Energiya",
        },
    ]

    for data in meditations_data:
        Meditation.objects.update_or_create(
            title=data["title"],
            defaults={
                "description": data["description"],
                "duration": data["duration"],
                "difficulty": data["difficulty"],
                "rating": data["rating"],
                "users_count": data["users_count"],
                "color1": data["color1"],
                "color2": data["color2"],
                "icon": data["icon"],
                "category": data["category"],
            },
        )

    # 2. Psixologik Testlar
    tests_data = [
        {
            "id": "1",
            "title": "Stress Darajasi Testi",
            "description": "PSS (Perceived Stress Scale) asosida stress darajangizni aniqlang",
            "category": "Stress",
            "duration": 5,
            "question_count": 10,
            "rating": 4.5,
            "color1": "0xFF5B9BD5",
            "color2": "0xFF4A90E2",
            "icon": "🧠",
            "questions": [
                (
                    "Oxirgi oyda kutilmagan hodisa tufayli qanchalik xafa bo'ldingiz?",
                    [
                        ("Hech qachon", 0),
                        ("Kamdan-kam", 1),
                        ("Ba'zan", 2),
                        ("Ko'pincha", 3),
                        ("Juda tez-tez", 4),
                    ],
                ),
                (
                    "Hayotingizdagi muhim narsalarni boshqara olmayotgandek his qildingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Kamdan-kam", 1),
                        ("Ba'zan", 2),
                        ("Ko'pincha", 3),
                        ("Juda tez-tez", 4),
                    ],
                ),
                (
                    "O'zingizni asabiy va stressed his qildingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Kamdan-kam", 1),
                        ("Ba'zan", 2),
                        ("Ko'pincha", 3),
                        ("Juda tez-tez", 4),
                    ],
                ),
                (
                    "Shaxsiy muammolaringizni hal qilish qobiliyatingizga ishondingizmi?",
                    [
                        ("Juda tez-tez", 0),
                        ("Ko'pincha", 1),
                        ("Ba'zan", 2),
                        ("Kamdan-kam", 3),
                        ("Hech qachon", 4),
                    ],
                ),
                (
                    "Narsalar sizning yo'lingizda ketayotganini his qildingizmi?",
                    [
                        ("Juda tez-tez", 0),
                        ("Ko'pincha", 1),
                        ("Ba'zan", 2),
                        ("Kamdan-kam", 3),
                        ("Hech qachon", 4),
                    ],
                ),
                (
                    "Qilishingiz kerak bo'lgan narsalarni eplashga qodir emasdek his qildingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Kamdan-kam", 1),
                        ("Ba'zan", 2),
                        ("Ko'pincha", 3),
                        ("Juda tez-tez", 4),
                    ],
                ),
                (
                    "Kundalik hayotingizdagi g'azablantiradigan narsalarni boshqara oldingizmi?",
                    [
                        ("Juda tez-tez", 0),
                        ("Ko'pincha", 1),
                        ("Ba'zan", 2),
                        ("Kamdan-kam", 3),
                        ("Hech qachon", 4),
                    ],
                ),
                (
                    "O'zingizni vaziyatni boshqarayotgandek his qildingizmi?",
                    [
                        ("Juda tez-tez", 0),
                        ("Ko'pincha", 1),
                        ("Ba'zan", 2),
                        ("Kamdan-kam", 3),
                        ("Hech qachon", 4),
                    ],
                ),
                (
                    "Boshqaruvingiz tashqarisida bo'lgan narsalar tufayli g'azablandingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Kamdan-kam", 1),
                        ("Ba'zan", 2),
                        ("Ko'pincha", 3),
                        ("Juda tez-tez", 4),
                    ],
                ),
                (
                    "Qiyinchiliklar shunchalik ko'payib ketdiki, ularni engib o'ta olmadingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Kamdan-kam", 1),
                        ("Ba'zan", 2),
                        ("Ko'pincha", 3),
                        ("Juda tez-tez", 4),
                    ],
                ),
            ],
        },
        {
            "id": "2",
            "title": "Tashvish Darajasi Testi",
            "description": "GAD-7 asosida tashvish darajangizni baholang",
            "category": "Tashvish",
            "duration": 4,
            "question_count": 7,
            "rating": 4.7,
            "color1": "0xFF9C27B0",
            "color2": "0xFF7B68EE",
            "icon": "💭",
            "questions": [
                (
                    "Asabiy, tashvishli yoki qo'rquvda bo'ldingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Bir necha kun", 1),
                        ("Yarmidan ko'p kun", 2),
                        ("Deyarli har kuni", 3),
                    ],
                ),
                (
                    "Tashvishlanishni to'xtata olmadingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Bir necha kun", 1),
                        ("Yarmidan ko'p kun", 2),
                        ("Deyarli har kuni", 3),
                    ],
                ),
                (
                    "Turli narsalar haqida haddan tashqari tashvishlandingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Bir necha kun", 1),
                        ("Yarmidan ko'p kun", 2),
                        ("Deyarli har kuni", 3),
                    ],
                ),
                (
                    "Dam olishda qiyinchilik sezdingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Bir necha kun", 1),
                        ("Yarmidan ko'p kun", 2),
                        ("Deyarli har kuni", 3),
                    ],
                ),
                (
                    "Shunchalik betoqat edingizki, jim o'tirib bo'lmadimi?",
                    [
                        ("Hech qachon", 0),
                        ("Bir necha kun", 1),
                        ("Yarmidan ko'p kun", 2),
                        ("Deyarli har kuni", 3),
                    ],
                ),
                (
                    "Osonlik bilan asabiylashdingiz yoki g'azablandingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Bir necha kun", 1),
                        ("Yarmidan ko'p kun", 2),
                        ("Deyarli har kuni", 3),
                    ],
                ),
                (
                    "Yomon narsa sodir bo'lishidan qo'rqdingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Bir necha kun", 1),
                        ("Yarmidan ko'p kun", 2),
                        ("Deyarli har kuni", 3),
                    ],
                ),
            ],
        },
        {
            "id": "3",
            "title": "Depressiya Testi",
            "description": "PHQ-9 asosida ruhiy holatni tekshirish",
            "category": "Depressiya",
            "duration": 5,
            "question_count": 5,
            "rating": 4.6,
            "color1": "0xFF81C784",
            "color2": "0xFF66BB6A",
            "icon": "🌿",
            "questions": [
                (
                    "Ishlarni qilishga qiziqish yoki zavq kamaydimi?",
                    [
                        ("Hech qachon", 0),
                        ("Bir necha kun", 1),
                        ("Yarmidan ko'p kun", 2),
                        ("Deyarli har kuni", 3),
                    ],
                ),
                (
                    "O'zingizni tushkun, depressiv yoki umidsiz his qildingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Bir necha kun", 1),
                        ("Yarmidan ko'p kun", 2),
                        ("Deyarli har kuni", 3),
                    ],
                ),
                (
                    "Uxlashda qiyinchilik yoki haddan tashqari uxlash?",
                    [
                        ("Hech qachon", 0),
                        ("Bir necha kun", 1),
                        ("Yarmidan ko'p kun", 2),
                        ("Deyarli har kuni", 3),
                    ],
                ),
                (
                    "Charchash yoki energiya kamligini his qildingizmi?",
                    [
                        ("Hech qachon", 0),
                        ("Bir necha kun", 1),
                        ("Yarmidan ko'p kun", 2),
                        ("Deyarli har kuni", 3),
                    ],
                ),
                (
                    "Ishtaha yo'qolishi yoki haddan tashqari ovqatlanish?",
                    [
                        ("Hech qachon", 0),
                        ("Bir necha kun", 1),
                        ("Yarmidan ko'p kun", 2),
                        ("Deyarli har kuni", 3),
                    ],
                ),
            ],
        },
        {
            "id": "4",
            "title": "IQ Testi",
            "description": "Mantiqiy fikrlash va muammolarni hal qilish qobiliyati",
            "category": "IQ",
            "duration": 15,
            "question_count": 2,
            "rating": 4.3,
            "color1": "0xFFFF9800",
            "color2": "0xFFF57C00",
            "icon": "🧩",
            "questions": [
                (
                    "2, 4, 8, 16, ... keyingi son nima?",
                    [("24", 0), ("32", 4), ("30", 1), ("20", 0)],
                ),
                (
                    "Agar barcha mushuklar hayvon bo'lsa va barcha hayvonlar tirik bo'lsa, mushuklar tirikmi?",
                    [("Ha, albatta", 4), ("Yo'q", 0), ("Bilmayman", 1), ("Ba'zan", 0)],
                ),
            ],
        },
        {
            "id": "5",
            "title": "Shaxsiyat Testi",
            "description": "Big Five shaxsiyat xususiyatlarini aniqlash",
            "category": "Shaxsiyat",
            "duration": 10,
            "question_count": 2,
            "rating": 4.8,
            "color1": "0xFFE91E63",
            "color2": "0xFFC2185B",
            "icon": "🎭",
            "questions": [
                (
                    "Yangi odamlar bilan tez tanishaman",
                    [
                        ("Mutlaqo noto'g'ri", 1),
                        ("Noto'g'ri", 2),
                        ("Neytral", 3),
                        ("To'g'ri", 4),
                        ("Mutlaqo to'g'ri", 5),
                    ],
                ),
                (
                    "Men ijodiy fikrlashni yaxshi ko'raman",
                    [
                        ("Mutlaqo noto'g'ri", 1),
                        ("Noto'g'ri", 2),
                        ("Neytral", 3),
                        ("To'g'ri", 4),
                        ("Mutlaqo to'g'ri", 5),
                    ],
                ),
            ],
        },
    ]

    for t_data in tests_data:
        test, created = PsychTest.objects.update_or_create(
            title=t_data["title"],
            defaults={
                "description": t_data["description"],
                "category": t_data["category"],
                "duration": t_data["duration"],
                "question_count": t_data["question_count"],
                "rating": t_data["rating"],
                "color1": t_data["color1"],
                "color2": t_data["color2"],
                "icon": t_data["icon"],
            },
        )

        # Clear existing questions to avoid duplicates if re-running
        test.questions.all().delete()

        for i, (q_text, options) in enumerate(t_data["questions"]):
            q = TestQuestion.objects.create(test=test, text=q_text, order=i)
            for opt_label, opt_value in options:
                TestOption.objects.create(question=q, label=opt_label, value=opt_value)

    # 3. Yutuqlar (Badges)
    badges_data = [
        (
            "🔥",
            "7 Kun Streak",
            "7 kun ketma-ket meditatsiya qiling",
            "meditation_streak",
            7,
        ),
        (
            "🧘",
            "10 Meditatsiya",
            "10 ta meditatsiya sessiyasini yakunlang",
            "meditation_count",
            10,
        ),
        ("📝", "50 Jurnal", "50 ta jurnal yozuvi kiriting", "journal_count", 50),
        ("🏅", "Stress Master", "5 ta psixologik testdan oting", "test_count", 5),
        ("💎", "Premium", "Premium obuna foydalanuvchisi", "meditation_count", 99999),
        ("🌟", "30 Kun", "30 kunlik faollik", "meditation_streak", 30),
    ]

    for icon, title, desc, req_type, req_val in badges_data:
        Badge.objects.update_or_create(
            title=title,
            defaults={
                "icon": icon,
                "description": desc,
                "requirement_type": req_type,
                "requirement_value": req_val,
            },
        )

    # 4. Foydalanuvchi Profili va Jurnal entries
    user, created = User.objects.get_or_create(
        username="jasur",
        defaults={
            "email": "jasur@gmail.com",
            "first_name": "Jasur",
            "last_name": "Karimov",
            "bio": "Psixologiya va shaxsiy rivojlanish bilan qiziqaman",
            "tests_completed": 12,
            "meditation_hours": 45,
            "journal_entries_count": 85,
        },
    )
    if not created:
        user.email = "jasur@gmail.com"
        user.bio = "Psixologiya va shaxsiy rivojlanish bilan qiziqaman"
        user.tests_completed = 12
        user.meditation_hours = 45
        user.journal_entries_count = 85
        user.save()

    sample_journal_entries = [
        {
            "date": "2026-02-24",
            "time": "09:30",
            "mood": "😄",
            "mood_rating": 5,
            "content": "Bugun juda yaxshi kun! Ertalab meditatsiya qildim va ish joyida muhim loyihani tugatdim.",
            "tags": ["ish", "meditatsiya", "energiya"],
            "stress_factors": [],
            "sleep_hours": 8,
            "exercise_minutes": 30,
            "water_glasses": 8,
        },
        {
            "date": "2026-02-23",
            "time": "21:15",
            "mood": "🙂",
            "mood_rating": 4,
            "content": "Yaxshi kun edi. Oila bilan vaqt o'tkazdim. Biroz charchadim lekin kayfiyatim yaxshi.",
            "tags": ["oila", "dam olish"],
            "stress_factors": ["ish"],
            "sleep_hours": 7,
            "exercise_minutes": 15,
            "water_glasses": 6,
        },
        {
            "date": "2026-02-22",
            "time": "18:45",
            "mood": "😐",
            "mood_rating": 3,
            "content": "O'rtacha kun. Ish joyida biroz stress bor edi. Kechqurun kitob o'qidim.",
            "tags": ["ish", "stress", "kitob"],
            "stress_factors": ["ish", "moliya"],
            "sleep_hours": 6,
            "exercise_minutes": 0,
            "water_glasses": 5,
        },
        {
            "date": "2026-02-21",
            "time": "20:00",
            "mood": "😟",
            "mood_rating": 2,
            "content": "Bugun qiyin kun edi. Ko'p muammolar bilan duch keldim.",
            "tags": ["stress", "muammo"],
            "stress_factors": ["ish", "sog'liq", "moliya"],
            "sleep_hours": 5,
            "exercise_minutes": 0,
            "water_glasses": 4,
        },
    ]

    for entry in sample_journal_entries:
        Journal.objects.get_or_create(
            user=user,
            content=entry["content"],
            defaults={
                "title": f"Yozuv - {entry['date']}",
                "mood": entry["mood"],
                "mood_rating": entry["mood_rating"],
                "sleep_hours": entry["sleep_hours"],
                "exercise_minutes": entry["exercise_minutes"],
                "water_glasses": entry["water_glasses"],
                "tags": entry["tags"],
                "stress_factors": entry["stress_factors"],
            },
        )

    print("Barcha ma'lumotlar qo'shildi! ✅")


if __name__ == "__main__":
    populate()
