"""日期映射设计验证，纯内存模拟日期唯一写入，不连接业务库。"""
from collections import Counter
from datetime import datetime, timezone, timedelta
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier, Lock
import random

def pick(day, keys, counts, last, rng):
    if not keys:
        return None
    pool = [k for k in keys if day-last.get(k,-999) > 30]
    if not pool:
        oldest = min(last[k] for k in keys)
        pool = [k for k in keys if last[k] == oldest]
    low = min(counts[k] for k in pool)
    return rng.choice(sorted(k for k in pool if counts[k] == low))

def simulate(size, days, expand=False):
    keys, counts, last, mapping = list(range(size)), Counter(), {}, {}
    rng = random.Random(20261213)
    for day in range(1,days+1):
        if expand and day==32:
            keys.extend(range(size,size+10))
        key=pick(day,keys,counts,last,rng)
        if key is None:
            continue
        if key in last:
            assert day-last[key] >= min(len(keys),31)
        mapping[day]=key
        counts[key]+=1
        last[key]=day
    return mapping,counts

def race():
    mappings = {}
    barrier, lock = Barrier(32), Lock()
    def read(candidate):
        day = '2026-12-13'
        assert day not in mappings
        barrier.wait(timeout=10)
        with lock:
            return mappings.setdefault(day,candidate)
    with ThreadPoolExecutor(max_workers=32) as pool:
        assert len(set(pool.map(read,range(32))))==1
    assert len(mappings)==1
    print('内存模拟 32 个并发首次访问，1 条映射、同一题')

if __name__=='__main__':
    m,c=simulate(100,10000)
    assert len(c)==100 and set(c.values())=={100}
    print('100 题模拟 10000 天，每题 100 次，最短间隔',min(i-j for i in m for j in range(max(1,i-100),i) if m[i]==m[j]))
    new,_=simulate(100,110,True)
    assert all(new[d]==m[d] for d in range(1,32))
    assert len(set(new.values()))==110
    print('第 31 天出题后新增 10 题，前 31 天不变，新题首次出现日',sorted(d for d,k in new.items() if k>=100))
    for n in [0,1,2,6,30,31,32]:
        rows,_=simulate(n,500)
        assert len(rows)==(500 if n else 0)
    print('空库、小题库及 30 天边界通过')
    zone=timezone(timedelta(hours=8))
    def visit(at):
        day=at.astimezone(zone).date().toordinal()
        if day not in dates:
            key=pick(day,[1,2],appearances,seen,rand)
            dates[day]=key
            seen[key]=day
            appearances[key]+=1
        return dates[day]
    dates, seen, appearances, rand={}, {}, Counter(), random.Random(123)
    before=datetime(2026,12,13,15,59,59,tzinfo=timezone.utc)
    after=before+timedelta(seconds=1)
    old=visit(before)
    assert visit(after)!=old and visit(after+timedelta(hours=1))==visit(after)
    assert len(dates)==2 and dates[before.astimezone(zone).date().toordinal()]==old
    print('北京时间 23:59:59 到次日 00:00:00 独立映射，同日重复访问结果一致')
    race()
