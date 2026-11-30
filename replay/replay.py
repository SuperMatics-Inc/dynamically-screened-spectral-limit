#!/usr/bin/env python3
"""Replay the finite rational checks for the spectral-threshold certificate."""
from fractions import Fraction as F
import sys

N = 60
M = 120
DEN = 10**16
UPPER_VECTOR = (10000000000000000, 2285728857171665, 704046656339301, 275037609785087, 129191132002498, 69558044963763, 41394031748582, 26538006071870, 18006343588504, 12770520078198, 9383231696270, 7096140188181, 5496523264836, 4344248054581, 3493180654454, 2850931664053, 2357144098654, 1971250189775, 1665296021143, 1419591853842, 1219995677945, 1056171283447, 920444530279, 807036263857, 711537869109, 630546407772, 561406711312, 502026402854, 450741438503, 406217157012, 367374624426, 333335223544, 303378555992, 276910163106, 253436561928, 232545782493, 213892079025, 197183834314, 182173926151, 168652006222, 156438274968, 145378434531, 135339575420, 126206807957, 117880491585, 110273947409, 103311564488, 96927230399, 91063033364, 85668198493, 80698237154, 76114310942, 71882851086, 67975558798, 64370125792, 61052640296, 58024825166, 55328868753, 53163607450, 52948629877)
TRIAL_VECTOR = (10000000000000000, 2285750049592560, 704056289079206, 275041795816157, 129193072574178, 69559005623526, 41394526282549, 26538260291204, 18006465352875, 12770564864077, 9383229868462, 7096109238739, 5496473698295, 4344186394184, 3493111059955, 2850856842259, 2357065836089, 1971169674811, 1665214044519, 1419508936601, 1219912154831, 1056087358258, 920360313149, 806951796658, 711453142873, 630461374669, 561321292813, 501940495187, 450654916126, 406129874581, 367286417583, 333245908722, 303287929344, 276817998607, 253342608623, 232449760813, 213793676035, 197082697661, 182069656427, 168544147276, 156326301592, 145261736640, 135217437543, 126078382296, 117744762116, 110129681258, 103157244806, 96760961723, 90882404852, 85470080607, 80478469181, 75867201443, 71600340283, 67645729189, 63974349490, 60559556589, 57375809130, 54395365430, 51574178972, 48725252731)
PILO = F(3141592653589793, 10**15)
PIHI = F(3141592653589794, 10**15)
SLO = F(524468, 10**7)
SHI = F(524476, 10**7)
DELTA = F(1, 10**11)

def atan_bounds(q, terms):
    a = sum((F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(terms)), F(0))
    b = a + F((-1)**terms, (2*terms+1)*q**(2*terms+1))
    return min(a, b), max(a, b)

def pi_proof():
    a,b = atan_bounds(5, 20)
    c,d = atan_bounds(239, 8)
    return PILO < 16*a-4*d and 16*b-4*c < PIHI

def off(i,j):
    return F(1,(i-j)**2)+F(1,(i+j+1)**2)

def harmonics(count):
    result=[F(0)]
    for j in range(1,count):
        result.append(result[-1]+F(1,j*j))
    return result

def ldl_minimum(h):
    """Exact first pivot, with rational lower bounds on all later pivots."""
    scale = 10**12
    first = -1 + 8*PILO*SHI
    lower = []
    for i in range(N):
        row = []
        for j in range(i+1):
            value = (-off(i, j) if i != j else
                     -F(1, (2*i+1)**2)+2*h[i]+8*PILO*SHI*(2*i+1))
            row.append((value.numerator*scale)//value.denominator)
        lower.append(row)
    for k in range(N):
        pivot = lower[k][k]
        assert pivot > 0
        if k:
            assert pivot*first.denominator > first.numerator*scale
        for i in range(k+1, N):
            assert lower[i][k] < 0
            for j in range(k+1, i+1):
                product = lower[i][k]*lower[j][k]
                lower[i][j] -= (product+pivot-1)//pivot
    return first


def calculate():
    assert pi_proof()
    assert SHI-SLO <= F(1,10**6)
    h=harmonics(M)
    v=[F(k,DEN) for k in UPPER_VECTOR]
    w=[F(k,DEN) for k in TRIAL_VECTOR]
    assert all(0 < q <= 1 for q in v)
    assert sum(v,F(0)) + F(10,2*N*N) < 2
    trial=F(0)
    for i in range(N):
        x=2*i+1
        trial += (F(1,x*x)-2*h[i]-8*PIHI*SLO*x)*w[i]*w[i]
        for j in range(i):
            trial += 2*off(i,j)*w[i]*w[j]
    assert trial > 0
    z=v+[F(10,(i+1)**3) for i in range(N,M)]
    for i in range(M):
        x=2*i+1
        row=(F(1,x*x)-2*h[i]-8*PILO*SHI*x)*z[i]
        for j in range(M):
            if i != j:
                row += off(i,j)*z[j]
        tail=F(20,(M+1)**3*(M-i-1)) if i<M-1 else F(40,(M+1)**3)
        assert row+tail <= -DELTA*z[i], i
    c=8*PILO*SHI*(2*N+1)-6
    assert c>0
    assert PILO > 3 and SHI > F(1,20)
    assert 16*M+474 < 24*M+12
    return (SLO,SHI,trial,c,F(25),ldl_minimum(h),PILO,PIHI)

if __name__ == '__main__':
    if not __debug__:
        sys.exit("This replay requires assertions; run Python without -O or -OO.")
    for i, value in enumerate(calculate()):
        print(str(i)+'\t'+str(value.numerator)+'/'+str(value.denominator))
