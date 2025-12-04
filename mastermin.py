import random
from main import tabell

def validSiffror(siffra):
    text = "".join(siffra.split())

    for i in text:
        if int(i) > 6:
            return False
        
        if len(text) > 4:
            return False
    
    return text

# ☑️ 🟥

def jämförelse(num, gissning):
    svaret = ""
    använda_index = set()  

    for i, g in enumerate(gissning):
        if i < len(num) and g == num[i]:
            svaret += "☑️ "
            använda_index.add(i)
            
        else:
            svaret += "_ "  
    
    svaret_lista = svaret.split()


    for i, g in enumerate(gissning):
        if svaret_lista[i] == "☑️":
            continue  

        hittad = False
        for j, n in enumerate(num):
            if n == g and j not in använda_index:
                svaret_lista[i] = "🟥"
                använda_index.add(j)
                hittad = True
                break

        if not hittad:
            svaret_lista[i] = ""  # ingenting

    
    return " ".join([x for x in svaret_lista])

    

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

            for i in range(1, 13):
                while True :
                    gissning = input("Ange gissning som följd av fyra siffror -> ")
                    rätt_siffror = validSiffror(gissning)

                    if not rätt_siffror:
                        continue
                    else:
                        svar = jämförelse(num, rätt_siffror)
                        gissningar.append([gissning, svar])
                        tabell(gissningar)

                        
            




                
            
       