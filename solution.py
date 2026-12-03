# -*- coding: utf-8 -*-
"""암 발생 현황 대시보드 - KPI/차트 데이터 집계 코드.

입력 : 암_발생자수.csv (연도, 유형명, 국제질병분류, 발생건수)
출력 : 결과.csv  - K5 차트 데이터 ('모든 암' 연도별 발생건수, 컬럼: 연도, 발생건수)
       kpi.json  - K1~K4 KPI 값 (대시보드 값 대조용)
"""
import csv
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.path.join(BASE, "암_발생자수.csv")
OUTPUT = os.path.join(BASE, "결과.csv")
KPI_OUTPUT = os.path.join(BASE, "kpi.json")

ALL_CANCER = "모든 암 All Cancers"


def load_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def to_int(value):
    return int(str(value).replace(",", "").strip())


def main():
    rows = load_rows(INPUT)
    # 공백/빈 행 정리
    rows = [
        {k.strip(): (v or "").strip() for k, v in r.items()}
        for r in rows
        if r.get("연도") and r.get("유형명")
    ]

    # K1 시계열 연도 수
    years = sorted({to_int(r["연도"]) for r in rows})
    k1 = len(years)

    # '모든 암' 연도별 발생건수 (K2, K4, K5 공통 기반)
    all_cancer = {}
    for r in rows:
        if r["유형명"] == ALL_CANCER:
            all_cancer[to_int(r["연도"])] = all_cancer.get(to_int(r["연도"]), 0) + to_int(r["발생건수"])
    series = sorted(all_cancer.items())  # [(연도, 발생건수), ...] 연도 오름차순
    if not series:
        raise ValueError(f"'{ALL_CANCER}' 유형 데이터가 없습니다.")

    # K2 '모든 암' 최댓값과 해당 연도
    k2_year, k2_value = max(series, key=lambda x: x[1])

    # K3 암종(유형) 총 수 - 서로 다른 유형명 개수
    k3 = len({r["유형명"] for r in rows})

    # K4 '모든 암' 변화 배수 (마지막연도 / 첫연도, 소수점 둘째 자리)
    first_year, first_val = series[0]
    last_year, last_val = series[-1]
    k4 = round(last_val / first_val, 2)

    # K5 '모든 암' 연도별 발생건수 -> 결과.csv
    with open(OUTPUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["연도", "발생건수"])
        for year, value in series:
            w.writerow([year, value])

    kpi = {
        "K1_시계열_연도수": k1,
        "K1_연도범위": f"{years[0]}~{years[-1]}",
        "K2_모든암_최댓값": k2_value,
        "K2_최댓값_연도": k2_year,
        "K3_암종_총수": k3,
        "K4_모든암_변화배수": f"{k4:.2f}",
        "K4_산식": f"{last_year}년 {last_val} / {first_year}년 {first_val}",
        "K5_차트데이터": [{"연도": y, "발생건수": v} for y, v in series],
    }
    with open(KPI_OUTPUT, "w", encoding="utf-8") as f:
        json.dump(kpi, f, ensure_ascii=False, indent=2)

    print(f"K1 시계열 연도 수      : {k1} ({years[0]}~{years[-1]})")
    print(f"K2 '모든 암' 최댓값    : {k2_value:,}건 ({k2_year}년)")
    print(f"K3 암종(유형) 총 수    : {k3}")
    print(f"K4 '모든 암' 변화 배수 : {k4:.2f} ({last_year}/{first_year})")
    print(f"K5 결과.csv 저장       : {len(series)}행 -> {OUTPUT}")


if __name__ == "__main__":
    main()
