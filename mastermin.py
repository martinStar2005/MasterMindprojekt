import random

def validSiffror(siffra):
    text = "".join(siffra.split())

    for i in text:
        if int(i) > 6:
            return False
    
    return text

# ☑️ 🟥

def jämförelse(num, gissning):
    svaret = ""
    upprapade_num = ""

    # vi ska jobba med
    for index, value in enumerate(gissning):
        if not value in upprapade_num:
            if value in num:
                if gissning[index] == num[index]:
                    svaret += "☑️ "
                    # upprapade_num += value
            
                else:
                    svaret += "🟥 "
                    

    print(svaret)
    

while True:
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
            




                
            
       