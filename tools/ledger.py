#!/usr/bin/env python3
"""수익 장부: 수입을 기록하고 재투자(크레딧)·기부 몫을 자동 계산합니다.

사용법:
  python3 tools/ledger.py add 2026-12-10 150000 "크몽 랜딩페이지 1건"
  python3 tools/ledger.py report
"""
import csv, sys, pathlib

LEDGER = pathlib.Path(__file__).resolve().parent.parent / "ledger.csv"
REINVEST_RATE = 0.10   # 수익의 10% → Claude 플랜/크레딧
DONATE_RATE = 0.05     # 수익의 5% → 기부

def load():
    if not LEDGER.exists():
        return []
    with LEDGER.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def add(date, amount, memo):
    new = not LEDGER.exists()
    with LEDGER.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "amount_krw", "memo"])
        w.writerow([date, int(amount), memo])
    print(f"기록됨: {date} {int(amount):,}원 ({memo})")

def report():
    rows = load()
    total = sum(int(r["amount_krw"]) for r in rows)
    by_month = {}
    for r in rows:
        by_month[r["date"][:7]] = by_month.get(r["date"][:7], 0) + int(r["amount_krw"])
    print(f"총 수익      {total:>12,}원")
    print(f"재투자 10%   {round(total*REINVEST_RATE):>12,}원")
    print(f"기부 5%      {round(total*DONATE_RATE):>12,}원")
    print(f"순수익       {total-round(total*REINVEST_RATE)-round(total*DONATE_RATE):>12,}원")
    for m in sorted(by_month):
        print(f"  {m}  {by_month[m]:>10,}원")

if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "add":
        add(sys.argv[2], sys.argv[3], " ".join(sys.argv[4:]) or "-")
    elif len(sys.argv) == 2 and sys.argv[1] == "report":
        report()
    else:
        print(__doc__)
