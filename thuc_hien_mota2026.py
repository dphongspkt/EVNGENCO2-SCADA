from __future__ import annotations

import calendar
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


YEAR_2025 = 2025
YEAR_2026 = 2026
DATA_2025_DIR = Path("du_lieu_van_hanh")
DATA_2026_DIR = Path("du_lieu_van_hanh_2026")
REPORT_DIR = Path("bao_cao_so_sanh_2025_2026")
REPORT_FILE = REPORT_DIR / "bao_cao_so_sanh_san_luong_2025_2026.md"
WARNING_LEVEL = 1000
REQUIRED_COLUMNS = ["timestamp", "san_luong", "trang_thai"]


def dinh_dang_so(value: float) -> str:
    return f"{value:,.2f}"


def lay_trang_thai(san_luong: float) -> str:
    if san_luong == 0:
        return "dung"
    if san_luong < 800:
        return "thap"
    if san_luong < 2400:
        return "binh_thuong"
    return "cao"


def sinh_san_luong_2026(timestamp: datetime) -> float:
    # Du lieu 2026 duoc tao co quy luat nhe theo mua va gio trong ngay,
    # giup bao cao so sanh co bien dong de quan sat.
    if random.random() < 0.018:
        return 0

    month_factor = {
        1: 0.96,
        2: 0.98,
        3: 1.02,
        4: 1.05,
        5: 1.08,
        6: 1.04,
        7: 1.10,
        8: 1.09,
        9: 1.03,
        10: 1.01,
        11: 0.99,
        12: 1.06,
    }[timestamp.month]
    hour_factor = 1.08 if 8 <= timestamp.hour <= 18 else 0.88
    noise = random.uniform(0.75, 1.18)
    value = 1450 * month_factor * hour_factor * noise
    return round(max(0.01, min(value, 3000)), 2)


def tao_file_thang_2026(month: int) -> int:
    days_in_month = calendar.monthrange(YEAR_2026, month)[1]
    start = datetime(YEAR_2026, month, 1, 0, 0, 0)
    end = datetime(YEAR_2026, month, days_in_month, 23, 50, 0)
    file_path = DATA_2026_DIR / f"T{month}.csv"

    rows = 0
    current = start
    with file_path.open("w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(REQUIRED_COLUMNS)

        while current <= end:
            san_luong = sinh_san_luong_2026(current)
            writer.writerow(
                [
                    current.strftime("%Y-%m-%d %H:%M:%S"),
                    san_luong,
                    lay_trang_thai(san_luong),
                ]
            )
            rows += 1
            current += timedelta(minutes=10)

    return rows


def tao_du_lieu_2026() -> int:
    random.seed(20260708)
    DATA_2026_DIR.mkdir(exist_ok=True)

    total_rows = 0
    for month in range(1, 13):
        total_rows += tao_file_thang_2026(month)
    return total_rows


def doc_du_lieu_nam(data_dir: Path, year: int) -> pd.DataFrame:
    frames: list[pd.DataFrame] = []

    for month in range(1, 13):
        file_path = data_dir / f"T{month}.csv"
        if not file_path.exists():
            raise FileNotFoundError(f"Khong tim thay file {file_path}")

        df = pd.read_csv(file_path)
        missing_columns = [column for column in REQUIRED_COLUMNS if column not in df.columns]
        if missing_columns:
            raise ValueError(f"{file_path.name} thieu cot: {', '.join(missing_columns)}")

        if df[REQUIRED_COLUMNS].isna().any().any():
            raise ValueError(f"{file_path.name} co du lieu trong cot bat buoc")

        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="raise")
        df["san_luong"] = pd.to_numeric(df["san_luong"], errors="raise")

        if not df["san_luong"].between(0, 3000).all():
            raise ValueError(f"{file_path.name} co san_luong ngoai khoang 0-3000")

        if not (df["timestamp"].dt.year == year).all():
            raise ValueError(f"{file_path.name} co timestamp khong thuoc nam {year}")

        if not (df["timestamp"].dt.month == month).all():
            raise ValueError(f"{file_path.name} co timestamp khong thuoc thang {month}")

        df["nam"] = year
        df["thang"] = df["timestamp"].dt.month
        df["quy"] = df["timestamp"].dt.quarter
        frames.append(df)

    return pd.concat(frames, ignore_index=True)


def tinh_thong_ke_quy(data: pd.DataFrame) -> pd.DataFrame:
    return (
        data.groupby(["nam", "quy"])
        .agg(
            tong_san_luong=("san_luong", "sum"),
            san_luong_trung_binh=("san_luong", "mean"),
            san_luong_min=("san_luong", "min"),
            san_luong_max=("san_luong", "max"),
            so_ban_ghi=("san_luong", "size"),
            duoi_canh_bao=("san_luong", lambda series: int((series < WARNING_LEVEL).sum())),
        )
        .reset_index()
    )


def tao_bang_markdown(df: pd.DataFrame) -> str:
    headers = [str(column) for column in df.columns]
    rows = [[str(value) for value in row] for row in df.to_numpy()]
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def ve_bieu_do_so_sanh_quy(comparison: pd.DataFrame) -> Path:
    chart_path = REPORT_DIR / "so_sanh_tong_san_luong_theo_quy.png"
    labels = [f"Quy {quarter}" for quarter in comparison["Quy"]]
    x_positions = range(len(labels))
    width = 0.35

    plt.figure(figsize=(10, 6))
    plt.bar(
        [position - width / 2 for position in x_positions],
        comparison["Tong 2025"],
        width=width,
        label="2025",
        color="#2563eb",
    )
    plt.bar(
        [position + width / 2 for position in x_positions],
        comparison["Tong 2026"],
        width=width,
        label="2026",
        color="#16a34a",
    )
    plt.xticks(list(x_positions), labels)
    plt.title("So sanh tong san luong theo quy nam 2025 va 2026")
    plt.xlabel("Quy")
    plt.ylabel("Tong san luong")
    plt.grid(axis="y", alpha=0.25)
    plt.legend()
    plt.tight_layout()
    plt.savefig(chart_path, dpi=150)
    plt.close()

    return chart_path


def tao_bao_cao(data_2025: pd.DataFrame, data_2026: pd.DataFrame) -> None:
    REPORT_DIR.mkdir(exist_ok=True)
    all_data = pd.concat([data_2025, data_2026], ignore_index=True)
    stats = tinh_thong_ke_quy(all_data)

    rows = []
    detail_sections = []
    for quarter in range(1, 5):
        row_2025 = stats[(stats["nam"] == YEAR_2025) & (stats["quy"] == quarter)].iloc[0]
        row_2026 = stats[(stats["nam"] == YEAR_2026) & (stats["quy"] == quarter)].iloc[0]
        diff = row_2026["tong_san_luong"] - row_2025["tong_san_luong"]
        percent = diff / row_2025["tong_san_luong"] * 100

        rows.append(
            {
                "Quy": quarter,
                "Tong 2025": row_2025["tong_san_luong"],
                "Tong 2026": row_2026["tong_san_luong"],
                "Chenh lech": diff,
                "Ty le thay doi": percent,
                "TB 2025": row_2025["san_luong_trung_binh"],
                "TB 2026": row_2026["san_luong_trung_binh"],
            }
        )

        trend = "tang" if diff >= 0 else "giam"
        detail_sections.append(
            f"""## Chi tiet Quy {quarter}

- Tong san luong 2025: **{dinh_dang_so(row_2025["tong_san_luong"])}**
- Tong san luong 2026: **{dinh_dang_so(row_2026["tong_san_luong"])}**
- Chenh lech 2026 so voi 2025: **{dinh_dang_so(diff)}** ({percent:.2f}%)
- San luong trung binh 2025: **{dinh_dang_so(row_2025["san_luong_trung_binh"])}**
- San luong trung binh 2026: **{dinh_dang_so(row_2026["san_luong_trung_binh"])}**
- So ban ghi duoi canh bao 2025: **{int(row_2025["duoi_canh_bao"])}**
- So ban ghi duoi canh bao 2026: **{int(row_2026["duoi_canh_bao"])}**

Nhan xet: Quy {quarter} nam 2026 {trend} {abs(percent):.2f}% ve tong san luong so voi cung quy nam 2025.
"""
        )

    comparison = pd.DataFrame(rows)
    chart_path = ve_bieu_do_so_sanh_quy(comparison)

    comparison_table = comparison.copy()
    comparison_table["Quy"] = comparison_table["Quy"].map(lambda value: f"Quy {value}")
    for column in ["Tong 2025", "Tong 2026", "Chenh lech", "TB 2025", "TB 2026"]:
        comparison_table[column] = comparison_table[column].map(dinh_dang_so)
    comparison_table["Ty le thay doi"] = comparison_table["Ty le thay doi"].map(
        lambda value: f"{value:.2f}%"
    )

    total_2025 = data_2025["san_luong"].sum()
    total_2026 = data_2026["san_luong"].sum()
    yearly_diff = total_2026 - total_2025
    yearly_percent = yearly_diff / total_2025 * 100

    best_quarter = comparison.loc[comparison["Chenh lech"].idxmax(), "Quy"]
    weakest_quarter = comparison.loc[comparison["Chenh lech"].idxmin(), "Quy"]

    report = f"""# Bao cao so sanh san luong nam 2025 va 2026

## 1. Tong quan

- Du lieu nam 2025: `{DATA_2025_DIR.as_posix()}`
- Du lieu nam 2026: `{DATA_2026_DIR.as_posix()}`
- So file moi nam: **12**
- Tong so dong nam 2025: **{len(data_2025)}**
- Tong so dong nam 2026: **{len(data_2026)}**
- Muc canh bao san luong: **{WARNING_LEVEL}**

## 2. Ket qua tao du lieu nam 2026

Da tao 12 file CSV tu `T1.csv` den `T12.csv` trong thu muc `{DATA_2026_DIR.as_posix()}`. Moi file co 3 cot `timestamp`, `san_luong`, `trang_thai`; timestamp cach nhau 10 phut va san luong nam trong khoang `0-3000`.

## 3. Bang so sanh theo quy

{tao_bang_markdown(comparison_table)}

![So sanh tong san luong theo quy]({chart_path.name})

{chr(10).join(section.strip() + chr(10) for section in detail_sections)}

## 4. Ket luan chung

Tong san luong nam 2025 la **{dinh_dang_so(total_2025)}**. Tong san luong nam 2026 la **{dinh_dang_so(total_2026)}**. Nam 2026 chenh lech **{dinh_dang_so(yearly_diff)}** so voi nam 2025, tuong ung **{yearly_percent:.2f}%**. Quy {int(best_quarter)} la quy co muc tang tot nhat, trong khi Quy {int(weakest_quarter)} la quy co chenh lech thap nhat khi so voi cung ky nam 2025.
"""

    REPORT_FILE.write_text(report, encoding="utf-8")


def main() -> None:
    generated_rows = tao_du_lieu_2026()
    data_2025 = doc_du_lieu_nam(DATA_2025_DIR, YEAR_2025)
    data_2026 = doc_du_lieu_nam(DATA_2026_DIR, YEAR_2026)
    tao_bao_cao(data_2025, data_2026)

    print(f"Da tao du lieu 2026: {generated_rows} dong")
    print(f"Da tao bao cao: {REPORT_FILE}")


if __name__ == "__main__":
    main()
