 Analisi delle Temperature Settimanali 

📌 Descrizione 
Questo progetto simula il funzionamento di una stazione meteo che registra le temperature orarie per una settimana (7 giorni × 24 ore). 
Il programma genera dati casuali di temperatura e calcola alcune statistiche giornaliere, tra cui: 
- Media delle temperature 
- Varianza 
- Deviazione standard 

 
 🧠 Struttura del progetto 
I dati sono organizzati in una lista di liste: 
7 liste (una per ogni giorno) 
Ogni lista contiene 24 valori (temperature orarie) 

 
⚙️ Funzionalità 

🔹 Generazione temperature 
Le temperature vengono generate casualmente in un intervallo: 
-3°C a 25°C 
 

🔹 Calcolo della media 
Calcola la temperatura media giornaliera: 
media = somma / numero_valori 
 

🔹 Calcolo della varianza 
Misura quanto le temperature si discostano dalla media: 
varianza = Σ (x - media)² / N 
 

🔹 Deviazione standard 
Radice quadrata della varianza: 
deviazione_standard = √varianza 
 

📦 Dipendenze 
Il progetto utilizza solo librerie standard: 
- random 
- math 
Non è necessario installare pacchetti aggiuntivi.
