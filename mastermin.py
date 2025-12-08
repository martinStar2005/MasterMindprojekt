import random
from main import tabell

def validSiffror(siffra):
    text = "".join(siffra.split())

    for i in text:
        if int(i) > 6 and int(i) < 1:
            return False
        
        if len(text) != 4:
            return False
    
    return text

# ☑️ 🟥

from collections import Counter

def jämförelse(num, gissning, nivå):

    svaret = [""] * len(gissning)


    antal = Counter(num)

    
    if nivå == "1":

        
        for i, g in enumerate(gissning):
            if g == num[i]:
                svaret[i] = "☑️"
                antal[g] -= 1   

        
        for i, g in enumerate(gissning):
            
            if svaret[i] == "☑️":
                continue

         
            if antal[g] > 0:
                svaret[i] = "🟥"
                antal[g] -= 1
            else:
                svaret[i] = ""

        return " ".join(svaret)


    elif nivå == "2":

    
        for i, g in enumerate(gissning):
            if g == num[i]:
                svaret[i] = "☑️"
                antal[g] -= 1

        for i, g in enumerate(gissning):
            if svaret[i] == "☑️":
                continue

            if antal[g] > 0:
                svaret[i] = "🟥"
                antal[g] -= 1
            else:
                svaret[i] = ""

        return " ".join(svaret)


    
def spel():
    while True:
        gissningar = []
        nivå = int(input("Ange önskad nivå: lättare (1), svårare (2) -> "))
        if not nivå in [1, 2]:
            continue
        else:
            if nivå == 1:
                num = ""
                for i in range(1,5):
                    randomNum = str(random.randint(1, 6))
                    while randomNum in num:
                        randomNum = str(random.randint(1, 6))
                    num += randomNum    

            elif nivå == 2:
                num = ""
                for i in range(1,5):
                    randomNum = str(random.randint(1, 6))
                    num += randomNum   

            for i in range(1, 13):
                while True :
                    gissning = input("Ange gissning som följd av fyra siffror -> ")
                    rätt_siffror = validSiffror(gissning)

                    if not rätt_siffror:
                        continue
                    else:
                        svar = jämförelse(num, rätt_siffror, "2")
                        gissningar.append([gissning, svar])
                        tabell(gissningar)

                        if rätt_siffror == num:
                            avgörande("W")
                        break

            avgörande("L", num)
            return  

            

def avgörande(ord, code=None):
    if ord == "W":
        print("Snyggt : -)")
        spela_om = input("vill du spela igen (j/n) ? ")

        if spela_om.lower() == "j":
            spel()

        else:
            print("ha en bra dag -)") 

    elif ord == "L":
        print(f"Nästa gång går det bättre! rätt rad var: {code}")    
        spela_om = input("vill du spela igen (j/n) ? ")    

        if spela_om.lower() == "j":
            spel()

        else:
            print("ha en bra dag -)") 
            return




spel()
                            

            




                
            
       