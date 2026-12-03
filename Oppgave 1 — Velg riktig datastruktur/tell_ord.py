# Her ser jeg at jeg har valgt feil, at tuple ikke passer godt til det oppgaven ber om. Jeg trur jeg heller ville valgt dict for akuratt dette. 
# Men den skriver ut ordne den finner og antallet selv om det blir feil
from collections import Counter

tekst = ["Hei", "hei,", "HEI!", "Ha", "det."]

print()

def tell_ord(tekst: str):
    word = tekst
    count = Counter(word)
    print(count)


tell_ord(tekst)


