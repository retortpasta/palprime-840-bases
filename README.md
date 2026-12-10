# A decimal prime palindromic in 840 bases

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed computational note

The decimal palindrome **1042014855584102401** is prime and palindromic in exactly **840** integer bases from 2 through (p-2), counting decimal and excluding the trivial base (p-1). This improves the 227-base example in [Prime Puzzles 1288, item 43](https://www.primepuzzles.net/puzzles/puzz_1288.htm), for the challenge in [Prime Puzzles 808](https://www.primepuzzles.net/puzzles/puzz_808.htm). We found no earlier report of the same example in targeted December 2026 searches; priority and a global optimum are not claimed. The smooth-(p-1) strategy and three-digit base identity were already used by [Bas van Dorst](https://github.com/basvandorst/praime/blob/main/writeup/808.md), building on methods in #808. Our example was found by using a meet-in-the-middle residue search on longer decimal palindromes.

## Reproduce

- `python3 verify.py`: verifies primality and all 840 base witnesses, no third-party modules.
- `c++ -O3 -std=c++17 count.cpp -o count && ./count > recount.txt && diff -u bases.txt recount.txt`: enumerates all possible bases and confirms there are no others. The counter prints counts by length to stderr.
- `python3 discover.py`: optional 17- and 19-digit discovery search; requires SymPy. Its score counts the selected three-digit form with base above 10 and adds 1 for decimal. It deliberately omits other bases and is not a claim about a global maximum.
- `paper/main.pdf`: paper with proof; `tectonic paper/main.tex` rebuilds it.

The 840 witnesses consist of the decimal representation, 836 three-digit ones of the form `[1,c,1]`, and three more: `1536595: [441321,758269,441321]`, `1646520: [384361,838157,384361]`, `53146627: [368,48456843,368]`.

OpenAI Codex assisted with mathematical analysis, code, verification and drafting. This note has not been refereed or independently replicated by an outside party.

Code: [MIT](LICENSE). Manuscript and prose: [CC BY 4.0](LICENSE-docs).
