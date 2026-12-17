"""Deterministic educational rules and helpers for TaleemBridge V2.

The pathway and centre records below are preserved from the supplied MVP.
Do not treat them as a complete national directory or as a guarantee of admission.
"""
from __future__ import annotations

from datetime import date
import re
from typing import Any


PATHWAY_RULES: dict[str, dict[str, Any]] = {
    "primary": {
        "label_urdu": "پرائمری (پانچویں جماعت تک)",
        "recommended": [
            {
                "stage": 1,
                "name_urdu": "بالغ خواندگی اور بنیادی حساب",
                "duration": "3–6 ماہ",
                "prereq": "کوئی نہیں",
            },
            {
                "stage": 2,
                "name_urdu": "تیز رفتار مڈل تعلیم (جماعت 6–8)",
                "duration": "12–18 ماہ",
                "prereq": "بنیادی خواندگی",
            },
            {
                "stage": 3,
                "name_urdu": "میٹرک / مساوی تعلیم (تصدیق شدہ NFE یا اوپن اسکولنگ)",
                "duration": "18–24 ماہ",
                "prereq": "جماعت 8 کی سطح",
            },
        ],
        "alternative": "متوازی طور پر کوئی مختصر فنی کورس (3–6 ماہ) بھی کیا جا سکتا ہے۔",
        "honest_note": "صرف پرائمری تعلیم کے بعد ایک سال میں میٹرک مکمل کرنا عام طور پر ممکن نہیں۔ یہ منصوبہ حقیقت پسندانہ مراحل دکھاتا ہے۔",
    },
    "middle": {
        "label_urdu": "مڈل (آٹھویں جماعت تک)",
        "recommended": [
            {
                "stage": 1,
                "name_urdu": "میٹرک کی تیاری / اوپن اسکولنگ میں داخلہ",
                "duration": "12 ماہ (تیاری)",
                "prereq": "جماعت 8 کی سطح یا مساوی",
            }
        ],
        "alternative": "متوازی فنی کورس بھی مفید ہو سکتا ہے۔",
        "honest_note": "ایک سال کا منصوبہ میٹرک کی تیاری کے لیے ہے، مکمل میٹرک کی ضمانت نہیں۔ داخلہ اور امتحان رجسٹریشن تصدیق شدہ پروگرام پر منحصر ہے۔",
    },
    "matric": {
        "label_urdu": "میٹرک یا اس سے زیادہ",
        "recommended": [
            {
                "stage": 1,
                "name_urdu": "فنی مہارت یا اعلیٰ تعلیم کے لیے رہنمائی",
                "duration": "3–12 ماہ",
                "prereq": "میٹرک یا مساوی",
            }
        ],
        "alternative": "آن لائن یا مقامی ادارے سے مزید تعلیم۔",
        "honest_note": "آپ کی موجودہ تعلیم کی بنیاد پر آگے بڑھنے کے راستے مختلف ہو سکتے ہیں۔",
    },
    "none": {
        "label_urdu": "کوئی رسمی تعلیم نہیں",
        "recommended": [
            {
                "stage": 1,
                "name_urdu": "بالغ بنیادی خواندگی اور حساب",
                "duration": "3–6 ماہ",
                "prereq": "کوئی نہیں",
            },
            {
                "stage": 2,
                "name_urdu": "پرائمری سطح کی تیز رفتار تعلیم",
                "duration": "6–12 ماہ",
                "prereq": "بنیادی خواندگی",
            },
        ],
        "alternative": "بنیادی خواندگی کے بعد فنی کورس بھی اختیار کیا جا سکتا ہے۔",
        "honest_note": "شروعات بنیادی خواندگی سے ہوتی ہے۔ یہ منصوبہ آپ کو قدم بہ قدم آگے بڑھائے گا۔",
    },
}

# This directory is carried over from the supplied MVP. It must be reviewed by
# an authorised administrator before being represented as currently verified.
VERIFIED_CENTRES: list[dict[str, str]] = [
    {
        "name": "خواتین خواندگی مرکز — راولپنڈی",
        "area": "راولپنڈی، صدر",
        "contact": "0333-5106401",
        "eligibility": "بالغ خواتین، کوئی جماعت کی شرط نہیں",
        "cost": "مفت",
        "timing": "صبح 9–12",
        "women_friendly": "ہاں — صرف خواتین اساتذہ",
        "last_verified": "2026-12-01",
    },
    {
        "name": "NFE سینٹر — اسلام آباد (G-9)",
        "area": "اسلام آباد، G-9",
        "contact": "051-9260977",
        "eligibility": "جماعت 5 پاس، عمر 15+",
        "cost": "معمولی فیس",
        "timing": "دوپہر 2–5",
        "women_friendly": "ہاں — خواتین کے لیے علیحدہ کلاس",
        "last_verified": "2026-11-28",
    },
]

GRADE_LABELS = {
    "none": "کوئی رسمی تعلیم نہیں",
    "primary": "پرائمری (پانچویں جماعت تک)",
    "middle": "مڈل (آٹھویں جماعت تک)",
    "matric": "میٹرک یا اس سے زیادہ",
}

GOAL_LABELS = {
    "matric": "میٹرک مکمل کرنا",
    "literacy": "پڑھنا لکھنا سیکھنا",
    "vocational": "فنی ہنر سیکھنا",
    "job": "نوکری کے قابل بننا",
    "further_study": "مزید تعلیم حاصل کرنا",
}

STUDY_TIME_LABELS = {
    "1-3": "1–3 گھنٹے",
    "3-6": "3–6 گھنٹے",
    "6-10": "6–10 گھنٹے",
    "10+": "10 سے زیادہ گھنٹے",
}

BARRIER_LABELS = {
    "cost": "اخراجات",
    "childcare": "بچوں کی دیکھ بھال",
    "transport": "سفر",
    "safety": "حفاظت",
    "family": "خاندانی اجازت یا تعاون",
}

REGION_LABELS = {
    "islamabad": "اسلام آباد",
    "rawalpindi": "راولپنڈی",
    "other": "کوئی دوسرا شہر",
    "not_say": "بتانا نہیں چاہتیں",
}

UNSUPPORTED_ANSWER_URDU = (
    "اس سوال کا جواب ہمارے پاس تصدیق شدہ نہیں ہے۔ "
    "کیا میں آپ کو کسی معاون سے رابطہ کرنے کا طریقہ دکھاؤں؟"
)


def get_pathway(grade: str) -> dict[str, Any]:
    """Return the approved pathway for a known education level."""
    return PATHWAY_RULES.get(grade, PATHWAY_RULES["none"])


def assess_goal(profile: dict[str, Any]) -> dict[str, str | bool]:
    """Match a learner's stated goal to the approved information we actually have.

    This intentionally refuses to fabricate course/provider pathways when the
    supplied MVP does not contain enough verified information.
    """
    grade = profile.get("last_grade", "none")
    goal = profile.get("goal", "matric")

    if goal == "matric" and grade in {"none", "primary", "middle"}:
        return {
            "status": "supported",
            "title": "میٹرک کی طرف تعلیمی راستہ",
            "message": "آپ کے موجودہ تعلیمی درجے کے مطابق منظور شدہ تعلیمی مراحل نیچے دکھائے گئے ہیں۔ داخلہ اور امتحان کی شرائط متعلقہ تصدیق شدہ ادارے سے معلوم کریں۔",
            "actionable": True,
        }

    if goal == "matric" and grade == "matric":
        return {
            "status": "clarify",
            "title": "آپ کی موجودہ تعلیم میٹرک یا اس سے زیادہ ہے",
            "message": "آپ نے میٹرک مکمل کرنے کا مقصد منتخب کیا ہے، جبکہ آپ نے اپنی موجودہ تعلیم میٹرک یا اس سے زیادہ بتائی ہے۔ اپنی درست سند یا اگلے تعلیمی مقصد کی تصدیق کسی معاون سے کریں۔",
            "actionable": False,
        }

    if goal == "literacy" and grade == "none":
        return {
            "status": "supported",
            "title": "بنیادی خواندگی کا راستہ",
            "message": "آپ کے منتخب کردہ مقصد اور موجودہ تعلیمی درجے کے لیے بالغ بنیادی خواندگی اور حساب کا منظور شدہ راستہ موجود ہے۔",
            "actionable": True,
        }

    if goal in {"vocational", "further_study"} and grade == "matric":
        return {
            "status": "partial",
            "title": "فنی مہارت یا مزید تعلیم کے لیے رہنمائی",
            "message": "موجودہ معلومات میں میٹرک یا اس سے زیادہ تعلیم رکھنے والوں کے لیے فنی مہارت یا اعلیٰ تعلیم کی رہنمائی شامل ہے۔ لیکن مخصوص کورس، ادارے، فیس، منظوری یا داخلے کی تفصیل موجود نہیں؛ کوئی انتخاب کرنے سے پہلے معاون اور متعلقہ ادارے سے تصدیق کریں۔",
            "actionable": True,
        }

    if goal == "vocational":
        return {
            "status": "partial",
            "title": "فنی مہارت کے امکان پر رہنمائی",
            "message": "موجودہ تعلیمی راستے میں فنی کورس کا متبادل ذکر موجود ہے، لیکن آپ کے درجے کے لیے مخصوص کورس، ادارے، فیس یا داخلے کی تصدیق شدہ تفصیل موجود نہیں۔ معاون سے بات کر کے درست راستہ معلوم کریں۔",
            "actionable": False,
        }

    return {
        "status": "needs_facilitator",
        "title": "اس مقصد کے لیے مزید تصدیق درکار ہے",
        "message": (
            "موجودہ منظور شدہ معلومات میں آپ کے منتخب کردہ مقصد اور تعلیمی درجے کے لیے "
            "مکمل، تصدیق شدہ راستہ یا اداروں کی فہرست موجود نہیں۔ ہم کوئی کورس، فیس یا داخلے کی ضمانت نہیں دیں گے۔ "
            "کسی معاون سے بات کر کے درست اگلا قدم معلوم کریں۔"
        ),
        "actionable": False,
    }


def generate_first_year_plan(profile: dict[str, Any]) -> str:
    """Generate a realistic first-year plan without implying qualification completion."""
    grade = profile.get("last_grade", "none")
    assessment = assess_goal(profile)
    study_time = STUDY_TIME_LABELS.get(profile.get("study_time", ""), "متعین نہیں")
    barriers = profile.get("barriers", []) or []

    lines = [
        "# آپ کا پہلے سال کا عملی منصوبہ",
        "",
        f"**موجودہ تعلیم:** {GRADE_LABELS.get(grade, GRADE_LABELS['none'])}",
        f"**مقصد:** {GOAL_LABELS.get(profile.get('goal', ''), 'متعین نہیں')}",
        f"**ہفتہ وار دستیاب وقت:** {study_time}",
        "",
        "یہ رہنمائی کا ابتدائی خاکہ ہے، داخلے یا سند کی ضمانت نہیں۔ اصل مدت ادارے، داخلے کی شرائط، سیکھنے کی رفتار اور حاضری کے مطابق بدل سکتی ہے۔",
        "",
    ]

    if not assessment["actionable"]:
        lines.extend(
            [
                "## پہلے 12 ماہ میں کرنے کے کام",
                "1. کسی معاون سے اپنی تعلیمی سند، مقصد اور دستیاب وقت کی بنیاد پر رہنمائی لیں۔",
                "2. متعلقہ کورس یا ادارے کے نام، منظوری، اہلیت، فیس، اوقات اور داخلے کی تاریخ تحریری طور پر معلوم کریں۔",
                "3. داخلہ لینے سے پہلے معلومات کی آزادانہ تصدیق کریں۔",
                "4. اپنے ہفتہ وار دستیاب وقت کے مطابق قابلِ عمل شیڈول ادارے یا استاد کے ساتھ طے کریں۔",
                "",
                "**اہم بات:** موجودہ ڈائریکٹری میں اس مقصد کے لیے مخصوص کورس یا ادارہ درج نہیں، اس لیے یہ ایپ کوئی نام یا فیس تجویز نہیں کرتی۔",
            ]
        )
    elif grade == "none":
        lines.extend(
            [
                "## پہلے 12 ماہ میں کرنے کے کام",
                "1. **ابتدائی 3–6 ماہ:** بالغ بنیادی خواندگی اور حساب کے مرحلے پر کام کریں۔",
                "2. **اس کے بعد:** بنیادی خواندگی مکمل ہونے اور اہلیت کی تصدیق کے بعد پرائمری سطح کی تیز رفتار تعلیم شروع کرنے کے امکان پر بات کریں۔ اس مرحلے کی درج شدہ مدت 6–12 ماہ ہے، اس لیے یہ پہلے سال سے آگے بھی جاری رہ سکتا ہے۔",
                "3. ہر مرحلے کے اختتام پر استاد یا متعلقہ ادارے سے اگلے مرحلے کی تیاری اور داخلے کی شرط کی تصدیق کریں۔",
                "",
                f"**منظور شدہ نوٹ:** {get_pathway(grade)['honest_note']}",
            ]
        )
    elif grade == "primary":
        lines.extend(
            [
                "## پہلے 12 ماہ میں کرنے کے کام",
                "1. **ابتدائی 3–6 ماہ:** بالغ خواندگی اور بنیادی حساب کا مرحلہ مکمل کرنے کی کوشش کریں۔",
                "2. **باقی مدت:** اگر بنیادی خواندگی مکمل ہو جائے اور داخلے کی شرائط پوری ہوں تو تیز رفتار مڈل تعلیم کے آغاز کے بارے میں تصدیق کریں۔ اس مرحلے کی درج شدہ مدت 12–18 ماہ ہے اور یہ پہلے سال سے آگے جاری رہ سکتا ہے۔",
                "3. میٹرک / مساوی تعلیم کو اگلا مرحلہ سمجھیں؛ اسے پہلے سال میں مکمل ہونے کا وعدہ نہ سمجھیں۔",
                "",
                f"**منظور شدہ نوٹ:** {get_pathway(grade)['honest_note']}",
            ]
        )
    elif grade == "middle":
        lines.extend(
            [
                "## پہلے 12 ماہ میں کرنے کے کام",
                "1. درج شدہ 12 ماہ میٹرک کی تیاری کے لیے مختص کریں۔",
                "2. اوپن اسکولنگ میں داخلے، امتحان کی رجسٹریشن، اہلیت اور اسناد کی قبولیت کی تصدیق متعلقہ پروگرام سے کریں۔",
                "3. تیاری مکمل ہونے کو میٹرک کی سند ملنے کے برابر نہ سمجھیں؛ امتحان اور سند کا عمل الگ ہو سکتا ہے۔",
                "",
                f"**منظور شدہ نوٹ:** {get_pathway(grade)['honest_note']}",
            ]
        )
    else:  # matric or higher; current approved record supports general guidance only.
        lines.extend(
            [
                "## پہلے 12 ماہ میں کرنے کے کام",
                "1. فنی مہارت یا اعلیٰ تعلیم کے لیے رہنمائی حاصل کریں۔ درج شدہ مدت 3–12 ماہ ہے۔",
                "2. کسی کورس یا ادارے کا انتخاب کرنے سے پہلے اس کی منظوری، اہلیت، فیس، اوقات اور سند کی حیثیت کی تصدیق کریں۔",
                "3. اپنی موجودہ سند اور دلچسپی کے مطابق اگلا تعلیمی یا فنی راستہ معاون کے ساتھ طے کریں۔",
                "",
                f"**منظور شدہ نوٹ:** {get_pathway(grade)['honest_note']}",
            ]
        )

    if barriers:
        barrier_names = [BARRIER_LABELS[b] for b in barriers if b in BARRIER_LABELS]
        if barrier_names:
            lines.extend(
                [
                    "",
                    "## آپ کی بتائی ہوئی رکاوٹیں",
                    "، ".join(barrier_names),
                    "ان رکاوٹوں پر داخلے سے پہلے معاون یا متعلقہ ادارے سے بات کریں۔ یہ ایپ مالی امداد، بچوں کی دیکھ بھال، ٹرانسپورٹ یا کسی دوسری سہولت کی ضمانت نہیں دیتی۔",
                ]
            )

    lines.extend(
        [
            "",
            f"**متبادل راستہ:** {get_pathway(grade)['alternative']}",
            "",
            "**یاد دہانی:** داخلہ، سند، فیس اور پروگرام کی دستیابی متعلقہ ادارے سے براہِ راست دوبارہ تصدیق کریں۔",
        ]
    )
    return "\n".join(lines)


def filter_centres(region: str) -> list[dict[str, str]]:
    """Return only centres in the selected city; 'other'/'not_say' returns none."""
    if region == "islamabad":
        return [c for c in VERIFIED_CENTRES if "اسلام آباد" in c["area"]]
    if region == "rawalpindi":
        return [c for c in VERIFIED_CENTRES if "راولپنڈی" in c["area"]]
    if region in {"other", "not_say"}:
        return []
    return []


def phone_to_tel(phone: str) -> str:
    """Keep only digits and an optional leading plus for a tel: URI."""
    digits = re.sub(r"[^0-9+]", "", phone or "")
    if digits.count("+") > 1 or ("+" in digits and not digits.startswith("+")):
        digits = digits.replace("+", "")
    return digits


def pakistan_whatsapp_number(phone: str) -> str:
    """Convert a Pakistani local mobile number to wa.me's country-code format."""
    digits = re.sub(r"\D", "", phone or "")
    if digits.startswith("0"):
        digits = "92" + digits[1:]
    elif not digits.startswith("92"):
        digits = "92" + digits
    return digits


def centre_verification_age(centre: dict[str, str], today: date | None = None) -> int | None:
    """Return days since last verification, or None when its date is invalid."""
    try:
        verified = date.fromisoformat(centre["last_verified"])
    except (KeyError, TypeError, ValueError):
        return None
    return ((today or date.today()) - verified).days
