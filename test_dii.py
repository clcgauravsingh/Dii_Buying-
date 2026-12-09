import io, pandas as pd, main

BULK = """Date,Symbol,Security Name,Client Name,Buy/Sell,Quantity Traded,Trade Price / Wght. Avg. Price,Remarks
07-DEC-2026,ABC,ABC Ltd,HDFC MUTUAL FUND - HDFC TOP 100,BUY,"1,000,000",300.00,-
07-DEC-2026,ABC,ABC Ltd,SBI LIFE INSURANCE CO LTD,BUY,200000,301.00,-
07-DEC-2026,ABC,ABC Ltd,GOLDMAN SACHS FUND (MAURITIUS) LTD,BUY,5000000,300.00,-
07-DEC-2026,XYZ,XYZ Ltd,AXIS MUTUAL FUND TRUSTEE LTD,BUY,100000,100.00,-
07-DEC-2026,XYZ,XYZ Ltd,AXIS MUTUAL FUND TRUSTEE LTD,SELL,50000,100.00,-
07-DEC-2026,QQQ,QQQ Ltd,LIC OF INDIA,SELL,900000,500.00,-
07-DEC-2026,RAM,RAM Ltd,RAMESH KUMAR,BUY,900000,500.00,-
07-DEC-2026,FOR,FOR Ltd,SINGAPORE GLOBAL MUTUAL FUND,BUY,900000,500.00,-
"""

def test_analyze():
    deals = main.normalize(pd.read_csv(io.StringIO(BULK)), "BULK")
    res = {r["symbol"]: r for r in main.analyze(deals, {"2026-12-04": {"ABC": 12.0}})}
    assert set(res) == {"ABC", "XYZ"}            # foreign, retail, net-sell excluded
    assert abs(res["ABC"]["net"] - (30 + 6.02)) < 1e-6
    assert res["ABC"]["streak"] == 2
    assert "[STRONG]" in main.block(res["ABC"])

if __name__ == "__main__":
    test_analyze(); print("OK")
