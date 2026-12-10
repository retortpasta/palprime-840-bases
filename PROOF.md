# Verification and completeness

## Prime certificate

For $p=1042014855584102401$ the complete factorization is

    p-1 = 2^11 · 3^3 · 5^2 · 7 · 11 · 13 · 17 · 37 · 59 · 103 · 197.

All listed factors are prime by trial division. For $a=47$, direct modular exponentiation gives $a^{p-1}=1$ modulo $p$, and $\gcd(a^{(p-1)/q}-1,p)=1$ for each distinct prime factor $q$ above. For any prime divisor $r$ of $p$, these checks force the order of $a$ modulo $r$ to be $p-1$: any proper divisor of $p-1$ divides $(p-1)/q$ for some prime $q$. Then $p-1$ divides $r-1$, hence $r\ge p$. This proves primality without relying on a probable-prime test.

## Certified count

For $2\le b\le p-2$ a base expansion with even length is not palindromic: an even-length palindrome is a multiple of $b+1$ because $b\equiv-1$ modulo $b+1$. Here $1<b+1<p$, contradicting primality. For $\lfloor\sqrt p\rfloor<b\le p-2$ the expansion has two digits, so all such bases are excluded. Our complete loop tests every integer from 2 through $\lfloor\sqrt p\rfloor$. At a three-digit base the leading digit is $\lfloor\lfloor p/b\rfloor/b\rfloor$, and the last is $p$ modulo $b$; equality suffices. At every longer base the program extracts and compares the full digit list. The program corrects its initial floating-point square root with exact 64-bit tests; all products used in the tests are at most $(\lfloor\sqrt p\rfloor+1)^2$ here. It returns 839 three-digit expansions and one 19-digit expansion (decimal).

Independently, for the leading digit 1, enumerate all divisors $b$ of $p-1$ and take exactly those for which $0\le(p-1)/b-b<b$. This yields 836 witnesses. Checking the four other reported bases by ordinary repeated division proves the lower bound of 840 without the large loop.

## Discovery

For odd decimal length $L=2h-1$, independent repeat digits $d_i$ ($0\le i<h$) contribute linearly via weights $10^i+10^{L-1-i}$ except the center, whose weight is $10^{h-1}$. Split the $h$ digits into two blocks, bucket one block by its weighted sum modulo 720720, and accept pairs whose residues sum to 1 modulo 720720. The residue class and divisor-window heuristic come from van Dorst's #808 example. This search selects examples; it does not certify optimality over all primes.
