import hashlib
s = '13883379999566983'
s += s[::-1]
for k in range(11):
    assert len(s) == 34 * 2**k
    assert s == s[::-1]
    assert sum((-1)**j * int(d) for j,d in enumerate(s)) % 11 == 0
    print(k, len(s), 'PASS')
    if k < 10:
        s += s[::-1]
print(hashlib.sha256(s.encode('ascii')).hexdigest())
