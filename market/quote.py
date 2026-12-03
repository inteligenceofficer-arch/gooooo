#!/usr/bin/env python3
"""이노스페이스(462350) 및 KOSPI/KOSDAQ 시세 조회 (KRX 시세를 중계하는 네이버 증권 API).
사용: python3 market/quote.py [종목코드]
"""
import json, sys, urllib.request

CODE = sys.argv[1] if len(sys.argv) > 1 else "462350"
H = {"User-Agent": "Mozilla/5.0"}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=15) as r:
        return json.load(r)

def line(label, d):
    return (f"{label}: {d.get('closePrice')} ({d.get('compareToPreviousPrice',{}).get('text','')} "
            f"{d.get('compareToPreviousClosePrice')}, {d.get('fluctuationsRatio')}%) "
            f"장상태={d.get('marketStatus')} 체결시각={d.get('localTradedAt')}")

s = get(f"https://m.stock.naver.com/api/stock/{CODE}/basic")
print(line(f"{s['stockName']}({CODE})", s))
info = get(f"https://m.stock.naver.com/api/stock/{CODE}/integration")
for i in info.get("totalInfos", []):
    if i["code"] in ("lastClosePrice", "openPrice", "highPrice", "lowPrice", "accumulatedTradingVolume", "marketValue"):
        print(f"  {i['key']}: {i['value']}")
for name in ("KOSPI", "KOSDAQ"):
    try:
        print(line(name, get(f"https://m.stock.naver.com/api/index/{name}/basic")))
    except Exception as e:
        print(f"{name}: 조회 실패 {e}")
