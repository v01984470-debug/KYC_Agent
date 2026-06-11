"""Generate sample KYC document images for demo scenarios."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SAMPLES_DIR = Path(__file__).resolve().parent.parent / "data" / "samples"


def _font(size: int = 22):
    for name in ("arial.ttf", "Arial.ttf", "DejaVuSans.ttf", "segoeui.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def _draw_document(title: str, fields: list[tuple[str, str]], filename: str, accent: str = "#1e3a5f"):
    img = Image.new("RGB", (900, 620), "#f8fafc")
    draw = ImageDraw.Draw(img)
    title_font = _font(30)
    label_font = _font(18)
    value_font = _font(20)

    draw.rectangle((0, 0, 900, 90), fill=accent)
    draw.text((30, 28), title, fill="white", font=title_font)
    draw.rectangle((30, 110, 870, 580), outline="#cbd5e1", width=2)

    y = 140
    for label, value in fields:
        draw.text((50, y), label, fill="#64748b", font=label_font)
        draw.text((260, y), value, fill="#0f172a", font=value_font)
        y += 48

    path = SAMPLES_DIR / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, format="PNG")
    return path


def main():
    docs = [
        (
            "CANADIAN PASSPORT — SAMPLE",
            [
                ("Full Name:", "Emily Catherine Johnson"),
                ("Date of Birth:", "1990-03-15"),
                ("Nationality:", "Canada"),
                ("Document No:", "AB123456"),
                ("Address:", "42 Maple Street, Toronto, ON M5V 2T6"),
                ("Expiry Date:", "2031-03-15"),
            ],
            "scenario1_passport.png",
            "#0f4c81",
        ),
        (
            "UTILITY BILL — SAMPLE",
            [
                ("Account Holder:", "Emily C. Johnson"),
                ("Service Address:", "42 Maple Street, Toronto, ON M5V 2T6"),
                ("Bill Date:", "2026-05-01"),
                ("Provider:", "Toronto Hydro"),
            ],
            "scenario1_utility_bill.png",
            "#14532d",
        ),
        (
            "RUSSIAN PASSPORT — SAMPLE",
            [
                ("Full Name:", "Andrei Nikolaevich Petrov"),
                ("Date of Birth:", "1978-11-22"),
                ("Nationality:", "Russia"),
                ("Document No:", "RF7891234"),
                ("Address:", "Ulitsa Tverskaya 15, Moscow, Russia"),
            ],
            "scenario2_passport.png",
            "#7f1d1d",
        ),
        (
            "PAKISTANI PASSPORT — SAMPLE",
            [
                ("Full Name:", "Hassan Ali Al-Rashid"),
                ("Date of Birth:", "1970-06-08"),
                ("Nationality:", "Pakistan"),
                ("Document No:", "PK4567890"),
                ("Address:", "Block 5, Industrial Area, Karachi"),
            ],
            "scenario3_passport.png",
            "#92400e",
        ),
        (
            "UTILITY BILL — SAMPLE",
            [
                ("Account Holder:", "Hassan A. Al-Rashid"),
                ("Service Address:", "Block 5, Industrial Area, Karachi"),
                ("Bill Date:", "2026-04-18"),
                ("Provider:", "K-Electric"),
            ],
            "scenario3_utility_bill.png",
            "#14532d",
        ),
    ]

    for title, fields, filename, accent in docs:
        path = _draw_document(title, fields, filename, accent)
        print(f"Created {path}")


if __name__ == "__main__":
    main()
