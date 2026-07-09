from __future__ import annotations

import calendar
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path


YEAR = 2025
OUTPUT_DIR = Path("du_lieu_van_hanh")
RANDOM_SEED = 20250708


def lay_trang_thai(san_luong: float) -> str:
    if san_luong == 0:
        return "dung"
    if san_luong < 800:
        return "thap"
    if san_luong < 2400:
        return "binh_thuong"
    return "cao"


def sinh_san_luong() -> float:
    # Tao mot phan nho thoi diem dung may de cot trang_thai co du y nghia.
    if random.random() < 0.02:
        return 0
    return round(random.uniform(0.01, 3000), 2)


def tao_file_thang(thang: int) -> int:
    so_ngay = calendar.monthrange(YEAR, thang)[1]
    bat_dau = datetime(YEAR, thang, 1, 0, 0, 0)
    ket_thuc = datetime(YEAR, thang, so_ngay, 23, 50, 0)
    duong_dan = OUTPUT_DIR / f"T{thang}.csv"

    so_dong = 0
    thoi_diem = bat_dau

    with duong_dan.open("w", encoding="utf-8", newline="") as file_csv:
        writer = csv.writer(file_csv)
        writer.writerow(["timestamp", "san_luong", "trang_thai"])

        while thoi_diem <= ket_thuc:
            san_luong = sinh_san_luong()
            writer.writerow(
                [
                    thoi_diem.strftime("%Y-%m-%d %H:%M:%S"),
                    san_luong,
                    lay_trang_thai(san_luong),
                ]
            )
            so_dong += 1
            thoi_diem += timedelta(minutes=10)

    return so_dong


def main() -> None:
    random.seed(RANDOM_SEED)
    OUTPUT_DIR.mkdir(exist_ok=True)

    tong_so_dong = 0
    for thang in range(1, 13):
        so_dong = tao_file_thang(thang)
        tong_so_dong += so_dong
        print(f"T{thang}.csv: {so_dong} dong")

    print(f"Tong so dong du lieu: {tong_so_dong}")


if __name__ == "__main__":
    main()
