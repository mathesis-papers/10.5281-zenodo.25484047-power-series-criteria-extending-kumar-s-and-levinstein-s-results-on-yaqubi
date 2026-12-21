"""Degree 3 and degree 7 for powers of two marked partition series."""
from math import comb

unit = [1] + [0] * 7


def mul(a, b):
    return [sum(a[i] * b[j-i] for i in range(j+1)) for j in range(8)]


def prefix(odd):
    p = unit
    for d in range(1, 8, 2 if odd else 1):
        p = mul(p, [1] + [j // d if j % d == 0 else 0 for j in range(1, 8)])
    return p


def check():
    f, g = prefix(False), prefix(True)
    assert f == [1, 1, 3, 5, 10, 15, 28, 41]
    assert g == [1, 1, 2, 4, 5, 8, 12, 16]
    assert mul(g, [f[j//2] if j % 2 == 0 else 0 for j in range(8)]) == f
    for name, series in [('A', f), ('B', g)]:
        print(name, 'degrees 0 to 7', *series)
        power = unit
        for k in range(1, 65):
            power = mul(power, series)
            assert power[3] == k*series[3] + k*(k-1)*series[2] + comb(k, 3)
            if (name == 'A' and k % 16 == 2) or (name == 'B' and k % 16 == 14):
                assert power[7] % 16 == 8
                print(name, k, 'degree 7 mod 16', power[7] % 16)
            if name == 'B' and k % 16 == 9:
                assert power[7] % 8 == 4
                print(name, k, 'degree 7 mod 8', power[7] % 8)
        assert [x % 16 for x in power] == unit
        print(name, 'power 64 mod 16 through degree 7', *unit)


if __name__ == '__main__':
    check()
