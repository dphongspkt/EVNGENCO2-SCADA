from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


DATA_DIR = Path("du_lieu_van_hanh")
REPORT_DIR = DATA_DIR / "bao_cao"
REPORT_FILE = REPORT_DIR / "bao_cao_san_luong.md"
WARNING_LEVEL = 1000
REQUIRED_COLUMNS = ["timestamp", "san_luong", "trang_thai"]


def dinh_dang_so(value: float) -> str:
    return f"{value:,.2f}"


def kiem_tra_cot(df: pd.DataFrame, file_path: Path) -> None:
    missing_columns = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing_columns:
        raise ValueError(f"{file_path.name} thieu cot: {', '.join(missing_columns)}")


def doc_file_thang(month: int) -> pd.DataFrame:
    file_path = DATA_DIR / f"T{month}.csv"
    if not file_path.exists():
        raise FileNotFoundError(f"Khong tim thay file {file_path}")

    df = pd.read_csv(file_path)
    kiem_tra_cot(df, file_path)

    if df[REQUIRED_COLUMNS].isna().any().any():
        raise ValueError(f"{file_path.name} co du lieu trong o bat buoc")

    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="raise")
    df["san_luong"] = pd.to_numeric(df["san_luong"], errors="raise")

    invalid_values = df.loc[~df["san_luong"].between(0, 3000), "san_luong"]
    if not invalid_values.empty:
        raise ValueError(f"{file_path.name} co san_luong ngoai khoang 0-3000")

    df["ngay"] = df["timestamp"].dt.date
    df["thang"] = df["timestamp"].dt.month
    df["quy"] = df["timestamp"].dt.quarter

    if not (df["thang"] == month).all():
        raise ValueError(f"{file_path.name} co timestamp khong thuoc thang {month}")

    return df


def doc_toan_bo_du_lieu() -> pd.DataFrame:
    frames = [doc_file_thang(month) for month in range(1, 13)]
    return pd.concat(frames, ignore_index=True)


def ve_bieu_do_quy(quarter: int, quarter_data: pd.DataFrame) -> Path:
    daily_total = quarter_data.groupby("ngay", as_index=False)["san_luong"].sum()
    chart_path = REPORT_DIR / f"bieu_do_quy_{quarter}.png"

    plt.figure(figsize=(14, 6))
    plt.plot(
        pd.to_datetime(daily_total["ngay"]),
        daily_total["san_luong"],
        color="#2563eb",
        linewidth=1.8,
        label="Tong san luong theo ngay",
    )
    plt.axhline(
        y=WARNING_LEVEL,
        color="#dc2626",
        linestyle="--",
        linewidth=1.5,
        label=f"Muc canh bao {WARNING_LEVEL}",
    )
    plt.title(f"San luong theo ngay - Quy {quarter}")
    plt.xlabel("Ngay")
    plt.ylabel("Tong san luong")
    plt.grid(True, alpha=0.25)
    plt.legend()
    plt.tight_layout()
    plt.savefig(chart_path, dpi=150)
    plt.close()

    return chart_path


def tao_bang_markdown(df: pd.DataFrame) -> str:
    headers = [str(column) for column in df.columns]
    rows = [[str(value) for value in row] for row in df.to_numpy()]
    separator = ["---" for _ in headers]

    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(separator) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")

    return "\n".join(lines)


def tao_nhan_xet_thang(monthly_stats: pd.DataFrame) -> str:
    max_row = monthly_stats.loc[monthly_stats["san_luong_trung_binh"].idxmax()]
    min_row = monthly_stats.loc[monthly_stats["san_luong_trung_binh"].idxmin()]
    difference = max_row["san_luong_trung_binh"] - min_row["san_luong_trung_binh"]

    return (
        f"Thang {int(max_row['thang'])} co san luong trung binh cao nhat "
        f"({dinh_dang_so(max_row['san_luong_trung_binh'])}). "
        f"Thang {int(min_row['thang'])} co san luong trung binh thap nhat "
        f"({dinh_dang_so(min_row['san_luong_trung_binh'])}). "
        f"Chenh lech giua hai thang la {dinh_dang_so(difference)}."
    )


def tao_bao_cao(data: pd.DataFrame) -> None:
    REPORT_DIR.mkdir(exist_ok=True)

    quarter_summary_rows = []
    quarter_sections = []

    for quarter in range(1, 5):
        quarter_data = data[data["quy"] == quarter]
        chart_path = ve_bieu_do_quy(quarter, quarter_data)

        total = quarter_data["san_luong"].sum()
        average = quarter_data["san_luong"].mean()
        min_value = quarter_data["san_luong"].min()
        max_value = quarter_data["san_luong"].max()
        row_count = len(quarter_data)
        warning_count = int((quarter_data["san_luong"] < WARNING_LEVEL).sum())

        quarter_summary_rows.append(
            {
                "Quy": f"Quy {quarter}",
                "Tong san luong": dinh_dang_so(total),
                "Trung binh": dinh_dang_so(average),
                "Nho nhat": dinh_dang_so(min_value),
                "Lon nhat": dinh_dang_so(max_value),
                "So ban ghi": row_count,
                "Duoi canh bao": warning_count,
            }
        )

        monthly_stats = (
            quarter_data.groupby("thang")
            .agg(
                san_luong_trung_binh=("san_luong", "mean"),
                tong_san_luong=("san_luong", "sum"),
                so_ban_ghi=("san_luong", "size"),
            )
            .reset_index()
        )

        monthly_table = monthly_stats.copy()
        monthly_table["Thang"] = monthly_table["thang"].map(lambda value: f"Thang {value}")
        monthly_table["San luong trung binh"] = monthly_table["san_luong_trung_binh"].map(dinh_dang_so)
        monthly_table["Tong san luong"] = monthly_table["tong_san_luong"].map(dinh_dang_so)
        monthly_table["So ban ghi"] = monthly_table["so_ban_ghi"]
        monthly_table = monthly_table[
            ["Thang", "San luong trung binh", "Tong san luong", "So ban ghi"]
        ]

        section = f"""
## Chi tiet Quy {quarter}

- Tong san luong quy: **{dinh_dang_so(total)}**
- San luong trung binh quy: **{dinh_dang_so(average)}**
- San luong nho nhat: **{dinh_dang_so(min_value)}**
- San luong lon nhat: **{dinh_dang_so(max_value)}**
- So ban ghi: **{row_count}**
- So ban ghi duoi muc canh bao `{WARNING_LEVEL}`: **{warning_count}**

![Bieu do Quy {quarter}]({chart_path.name})

### So sanh cac thang trong Quy {quarter}

{tao_bang_markdown(monthly_table)}

Nhan xet: {tao_nhan_xet_thang(monthly_stats)}
"""
        quarter_sections.append(section.strip())

    summary_table = pd.DataFrame(quarter_summary_rows)
    total_year = data["san_luong"].sum()
    average_year = data["san_luong"].mean()
    best_quarter = summary_table.iloc[
        summary_table["Tong san luong"].str.replace(",", "").astype(float).idxmax()
    ]["Quy"]
    lowest_quarter = summary_table.iloc[
        summary_table["Tong san luong"].str.replace(",", "").astype(float).idxmin()
    ]["Quy"]

    report = f"""# Bao cao san luong van hanh nam 2025

## 1. Tong quan du lieu

- Thu muc du lieu dau vao: `{DATA_DIR.as_posix()}`
- So file CSV da doc: **12**
- Tong so dong du lieu: **{len(data)}**
- Khoang thoi gian: **{data["timestamp"].min()}** den **{data["timestamp"].max()}**
- Muc canh bao san luong: **{WARNING_LEVEL}**

## 2. Tong hop theo quy

{tao_bang_markdown(summary_table)}

{chr(10).join(section + chr(10) for section in quarter_sections)}

## Ket luan chung

Tong san luong ca nam la **{dinh_dang_so(total_year)}** va san luong trung binh moi lan ghi nhan la **{dinh_dang_so(average_year)}**. {best_quarter} la quy co tong san luong cao nhat, trong khi {lowest_quarter} la quy co tong san luong thap nhat. Cac bieu do theo ngay da duoc tao kem duong canh bao `{WARNING_LEVEL}` de ho tro quan sat xu huong va nhan dien cac giai doan san luong thap.
"""

    REPORT_FILE.write_text(report, encoding="utf-8")


def main() -> None:
    data = doc_toan_bo_du_lieu()
    tao_bao_cao(data)
    print(f"Da tao bao cao: {REPORT_FILE}")


if __name__ == "__main__":
    main()
