# analisi delle temperature
#una stazione meteo ha registrato le temperature (°c) di ogni ora per 7 giorni. devi calcolare statistiche giornaliere
#e trovare la giornata piu calcda e piu fredda della settimana. struttura dati: lista di liste(7 giorni x 24 ore)
import random
import math

def riempi_temperatura(lunedi):
    for i in range(0,24):
        temperatura=random.randint(-3,25)
        lunedi.append(temperatura)
    return(lunedi)

def media_temp(lunedi):
    somma=0
    for i in range(0,len(lunedi)):
        somma=somma+lunedi[i]
    media=somma/len(lunedi)
    return(media)

def varianza_temperature(lunedi,media):
    varianza=0
    for i in range(0,24):
        varianza=varianza+(lunedi[i]-media)**2
    return(varianza)

def deviazione_standard(varianza):
    dev= math.sqrt(varianza)
    return(dev)
        
        


if __name__ =="__main__":
    lunedi = []
    martedi = []
    mercoledi = []
    giovedi = []
    venerdi = []
    sabato = []
    domenica =[]
    riempi_temperatura(lunedi)
    print(lunedi)
    riempi_temperatura(martedi)
    print(martedi)
    riempi_temperatura(mercoledi)
    print(mercoledi)
    riempi_temperatura(giovedi)
    print(giovedi)
    riempi_temperatura(venerdi)
    print(venerdi)
    riempi_temperatura(sabato)
    print(sabato)
    riempi_temperatura(domenica)
    print(domenica)
    
    media_lunedi=media_temp(lunedi)
    print(media_lunedi)
    media_martedi=media_temp(martedi)
    print(media_martedi)
    media_mercoledi=media_temp(mercoledi)
    print(media_mercoledi)
    media_giovedi=media_temp(giovedi)
    print(media_giovedi)
    media_venerdi=media_temp(venerdi)
    print(media_venerdi)
    media_sabato=media_temp(sabato)
    print(media_sabato)
    media_domenica=media_temp(domenica)
    print(media_domenica)
    
    varaiazione_lunedi=varianza_temperature(lunedi,media_lunedi)
    print(varaiazione_lunedi)
    varaiazione_martedi=varianza_temperature(martedi,media_martedi)
    print(varaiazione_martedi)
    varaiazione_mercoledi=varianza_temperature(mercoledi,media_mercoledi)
    print(varaiazione_mercoledi)
    varaiazione_giovedi=varianza_temperature(giovedi,media_giovedi)
    print(varaiazione_giovedi)
    varaiazione_venerdi=varianza_temperature(venerdi,media_venerdi)
    print(varaiazione_venerdi)
    varaiazione_sabato=varianza_temperature(sabato,media_sabato)
    print(varaiazione_sabato)
    varaiazione_domenica=varianza_temperature(domenica,media_domenica)
    print(varaiazione_domenica)
    
    deviazione_standard_lunedi=deviazione_standard(varaiazione_lunedi)
    print(deviazione_standard_lunedi)
    deviazione_standard_martedi=deviazione_standard(varaiazione_martedi)
    print(deviazione_standard_martedi)
    deviazione_standard_mercoledi=deviazione_standard(varaiazione_mercoledi)
    print(deviazione_standard_mercoledi)
    deviazione_standard_giovedi=deviazione_standard(varaiazione_giovedi)
    print(deviazione_standard_giovedi)
    deviazione_standard_venerdi=deviazione_standard(varaiazione_venerdi)
    print(deviazione_standard_venerdi)
    deviazione_standard_sabato=deviazione_standard(varaiazione_sabato)
    print(deviazione_standard_sabato)
    deviazione_standard_domenica=deviazione_standard(varaiazione_domenica)
    print(deviazione_standard_domenica)