from collections import Counter

# lista mer brukernavn og duplikatene
brukernavn = ["kari", "ola", "kari", "per", "ola", "kari"]

# definerer en funksjon med brukernavn som parameter
def finn_duplikater(brukernavn: list[str]):

    count = Counter(brukernavn) # teller antall like navn den finner
    duplicates = list(filter(lambda x: count[x] > 1, count)) # ser etter duplikanene og legger til en ny liste med navn som er duplisert
    print(duplicates) # Skriver ut lista med navn som har duplikater


finn_duplikater(brukernavn) 


"""
mine oppslag: 
https://medium.com/@uppulanaveenofficial/python-pro-tip-find-duplicates-in-a-list-without-using-loops-9d8f81bad6c9
"""