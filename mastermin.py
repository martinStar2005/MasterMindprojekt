import random

def validSiffror(siffra):
    text = siffra.replace(" ", "")
    return text

def validation_all_siffror(siffra):
    my_list = list(siffra)
    for i in my_list:
        if int(i) > 6:
            return False
    return True    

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
                gissning = input("Ange gissning som följd av fyra siffror -> ")
                while len(gissning) != 4 :
                    gissning = input("Ange gissning som följd av fyra siffror -> ")
                rätt_siffror = validSiffror(gissning)
                hela_siffror = validation_all_siffror(rätt_siffror)

                if not hela_siffror:
                    print("fel")
                




                
            
       