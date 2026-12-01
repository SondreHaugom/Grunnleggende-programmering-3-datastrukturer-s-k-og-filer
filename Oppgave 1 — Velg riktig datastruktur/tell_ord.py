from collections import Counter

tekst = "Hei hei, HEI!", "Ha det"

def tell_ord(tekst: str):
    words = tekst
    counts = Counter(words)
    
    print(counts) 



tell_ord(tekst)

