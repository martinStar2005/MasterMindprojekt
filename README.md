# Mastermind 
grupp: Samuel, Alan, Martin  
20 november: Vi kollade igenom film och skriv ner plannering, vad vi ska ha med i koden och hur den ska fungera.  
24 november: Vi började skriva koden. Vi skapade en lättare(1) och svårare(2) nivåer i spelet som slumpar talet annorlunda broednde på nivå. Samt användare kunde skriva in talet.  
27 november: Koden var på Martins dator så kunde inte jobba riktigt men har ändå skrivit tabll på annan datorn. 

🎮 Mastermind – Python Projekt

📌 Beskrivning
Detta projekt är ett konsolbaserat spel inspirerat av Mastermind, utvecklat i Python.
Spelaren ska gissa en hemlig kod bestående av fyra siffror mellan 1 och 6. Spelet ger feedback efter varje gissning med symboler som visar hur nära gissningen är rätt svar.
Projektet har utvecklats under 5 dagar där varje dag fokuserade på olika delar av funktionalitet, struktur och förbättringar.

⚙️ Funktioner
Två svårighetsnivåer:
Nivå 1 (lättare): Inga upprepade siffror
Nivå 2 (svårare): Upprepade siffror tillåtna
Max 12 gissningar
Tydlig feedback:
☑️ Rätt siffra på rätt plats
🟥 Rätt siffra på fel plats
Validering av användarinmatning
Tabellvisning av tidigare gissningar
Möjlighet att spela igen efter vinst eller förlust

🧠 Spelregler
Koden består av 4 siffror
Varje siffra är mellan 1 och 6
Spelaren matar in fyra siffror per gissning
Spelet avslutas vid:
Rätt gissning (vinst)
12 felaktiga gissningar (förlust)

📅 Arbetslogg (5 dagar)

Dag 1
Planering av spelets struktur
Grundidé och regler definierades
Skapade slumpmässig kodgenerator
Implementerade nivåsystem (1 & 2)

Dag 2
Funktion för validering av användarinmatning
Säkerställde att endast siffror 1–6 accepteras
Kontrollerade att exakt fyra siffror matas in
Dag 3

Implementerade jämförelsealgoritmen
Använde Counter för korrekt hantering av dubletter
Lade till symbolbaserad feedback (☑️ och 🟥)

Dag 4
Skapade historik för gissningar
Implementerade tabellvisning via extern funktion
Förbättrade spel-loop och flöde

Dag 5
Lade till vinst- och förlusthantering
Implementerade möjlighet att spela igen
Städade koden och förbättrade läsbarheten
Sluttestade hela spelet
