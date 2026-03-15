"""
Hovedprogram for support. Proskjektoppgave i faget py1010.
Kristian Holmås (krhol6730@usn.no)
Oppdatert 2026 03 14
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Del a

data = pd.read_excel("support_uke_24.xlsx") # Lese inn data fra filen support_uke_24.xlsx
#print(data)

u_dag = data["Ukedag"].values # Lagre data fra kolonne 1
#print(u_dag)

kl_slett = data["Klokkeslett"].values # Lagre data fra kolonne 2
#print(kl_slett)

varighet = data["Varighet"].values # Lagre data fra kolonne 3
#print(varighet)

score = data["Tilfredshet"].values # Lagre data fra kolonne 4
#print(score)

# Del b

ant_dag = np.zeros(5) #Vektor som holder styr på antall dager
dager = ["Mandag", "Tirsdag", "Onsdag", "Torsdag", "Fredag"] # Vektor med dager

for dag in u_dag:       # Lopper igjennom ukedagene
    if dag == "Mandag": # Sjekker om dag er lik mandag
        ant_dag[0] += 1 # Øker antall mandager med 1
    if dag == "Tirsdag": # Sjekker om dag er lik tirsdag
        ant_dag[1] += 1 # Øker antall tirsdager med 1
    if dag == "Onsdag": # Sjekker om dag er lik onsdag
        ant_dag[2] += 1 # Øker antall onsdager med 1
    if dag == "Torsdag": # Sjekker om dag er lik torsdag
        ant_dag[3] += 1 # Øker antall torsdager med 1
    if dag == "Fredag": # Sjekker om dag er lik fredag
        ant_dag[4] += 1 # Øker antall tirsdager med 1
        
#print(ant_dag)

plt.figure()
plt.bar(dager, ant_dag) # Søylediagram som viser antall henvendelse for hver av de 5 ukedagene
plt.xlabel("dag")
plt.ylabel("antall henvendelser")

# Del c 

def til_sekunder(x):           # Omgjør varighet til sekunder
    t, m, sek = map(int, x.split(':'))
    return t*3600 + m*60 + sek

ant_sekunder = np.size(varighet)
sekunder = np.zeros(ant_sekunder)
maks_sekunder = 0
min_sekunder = 10000

for i in range(0, ant_sekunder): # Looper gjennom varighet
    sekunder[i] = til_sekunder(varighet[i])
    if sekunder[i] > maks_sekunder: # Finner lengst varighet
        maks_sekunder = sekunder[i]
        i_maks = i
    if sekunder[i] < min_sekunder:
        min_sekunder = sekunder[i] # Finner korteste varighet
        i_min =  i
     
#print(sekunder)
#print (maks_sekunder)
#print(min_sekunder)

print("Lengste samtaletid:", varighet[i_maks])
print("Korteste samtaletid:", varighet[i_min])

# Del d

sum_sekunder = 0

for i in range(0,ant_sekunder):     # Looper sekunder og summerer
    sum_sekunder += sekunder[i]
    
snitt_sekunder = sum_sekunder/ant_sekunder # Regner ut gjennomsnittlig samtaletid i sekunder

#print(snitt_sekunder)    

snitt_timer = snitt_sekunder/3600 # Regner om til timer
snitt_minutter = (snitt_timer-int(snitt_timer))*60  # Regner om til minutter
snitt_sekunder = (snitt_minutter - int(snitt_minutter))*60 # Regner om til sekunder

print("Gjennsnittlig samtaletid:", int(snitt_timer), "timer", int(snitt_minutter), "minutter", int(snitt_sekunder), "sekunder" )

# Del e

support = np.zeros(4) 

for tid in kl_slett:    # Looper gjennom kl_slett
    t, m, sek = map(int, tid.split(':'))
    if t < 10:          # Sjekker om klokka er mellom 8 og 10
        support[0] += 1
    elif t < 12:        # Sjekker om klokka er mellom 10 og 12
        support[1] += 1
    elif t < 14:        # Sjekker om klokka er mellom 12 og 14
        support[2] += 1
    else:               # Sjekker om klokka er mellom 14 og 16
        support[3] += 1
 
#print(support)

tekst = ["8-10", "10-12", "12-14", "14-16"]

plt.figure()
plt.pie(support, labels = tekst, autopct = "%1.1f%%")   

# del f

scorelog = np.zeros(3)

for s in score:
    if s != "nan":
        if s <= 6:              # Score mellom 1 og 6
            scorelog[0] += 1
        elif s <= 8:            # Score på 7 og 8
            scorelog[1] += 1
        elif s <= 10:           # Score på 9 og 10
            scorelog[2] += 1

scorelogtot = np.sum(scorelog) # Sum av alle score

#print(scorelog)
#print(scorelogtot)

pct_neg = scorelog[0]/scorelogtot*100 # Prosent negative kunder
pct_pos = scorelog[2]/scorelogtot*100 # Prosent positive kunder

#print(pct_neg)
#print(pct_pos)

NPS = pct_pos - pct_neg # Net Promoter Score

print("Supportavdelingens NPS:", f"{NPS:.3f}")
