#!/usr/bin/env python3
"""Test marker tail signs and reconstruct a strictly improving split."""
from midpoint import tail_value


def require(condition, reason):
    if not condition:
        raise AssertionError(reason)


def marker_prefix(n, run):
    m = n // 2
    left = [0,1]
    right = [0,1]
    for i in range(2,m+1):
        s = available(left,right,i)
        left.append(0 if i <= run else s)
        right.append(s-left[i])
    return left,right


def available(left,right,i):
    return sum(left[j]*right[i-j] for j in range(1,i))


def fibonacci(run, end):
    f = [1]
    for k in range(1,end+1):
        f.append(sum(f[max(0,k-run):k]))
    return f


def diffs(run, f, end):
    return {
        k:f[k]-f[k-1]-sum(f[j]*f[k-run-1-j] for j in range(k-run))
        for k in range(1,end+1)
    }


if __name__ == '__main__':
    for run in range(2,7):
        f = fibonacci(run, 300)
        differences = diffs(run,f,300)
        first = next(k for k in differences if differences[k]<0)
        print(f"marker {run}: first negative sign at deficit {first}")
        for n in (2*first-1, 2*first+1):
            left,right = marker_prefix(n,run)
            h = n//2
            value = tail_value(n,left,right)
            marker = f[n-run-1]
            require((value>marker)==any(differences[k]<0 for k in range(1,n-h)), "sign criterion")
            print(f"  n={n}: marker {marker}; optimal after fixed marker prefix {value}")
