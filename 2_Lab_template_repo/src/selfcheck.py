"""Answer checker for 01a_self_check. Stores hashes, not answers."""
import hashlib

_H = {
 "1": "a256147c9ed7998d36a10038d1eaa7ea",
 "2": "d1c1a2daad72f9d116f600c1c542b573",
 "3": "049d9c1bd4cc690e652086d678a15025",
 "4": "d59c7c85780455f760ecf00b534f388a",
 "5": "7059b7dea43da04fd342088d7c1698f0",
 "6": "a74a4936bf4b1bbcf84314c65277fa97",
 "7": "25df35de87aa441b88f22a6c2a830a17",
 "8": "d6ef5f7fa914c19931a55bb262ec879c",
 "9": "cf67355a3333e6e143439161adc2d82e",
 "10": "ee0f827fe45c91c956bacfd78d91d47b"
}
_done = {}


def check(q, answer):
    ok = hashlib.md5(str(answer).strip().lower().encode()).hexdigest() == _H[str(q)]
    _done[q] = ok
    print(f"Task {q}: " + ("correct" if ok else "not yet; see the hint and the semester 1 notebook"))


def score():
    n = sum(_done.values())
    print(f"{n}/10 correct")
    if n < 7:
        print("Work through the semester 1 notebooks named in the hints before Week 2.")
    return n
