# Resten av koden finns på Martins dator

def tabell(gissningar):
    print("Drag #       Drag        Feedback")
    print("----------------------------------")
    for i in range(11, -1, -1):
        print("")
        
        if len(gissningar) > i:
            
            print(f"{i +1}           {gissningar[i][0]}        {gissningar[i][1]}")
        else:
            print(i + 1)

