[← Lidlomix Pro](../README.md)　|　[Polski](pl.md) · [English](en.md) · [Deutsch](de.md) · [Français](fr.md) · **Italiano** · [Español](es.md)

# Come funziona Lidlomix Pro

**Monsieur Cuisine Connect · situazione al 31 dicembre 2026**

Lidlomix Pro è un’app Android indipendente per alcuni modelli di Connect. Questa pagina descrive il comportamento osservabile dell’app e le prove svolte dall’autore del progetto. Il codice sorgente rimane privato. Gli esempi si riferiscono a una versione di prova e non definiscono un’API pubblica.

## Componenti e responsabilità

| Componente | Funzione | Verifica separata |
| --- | --- | --- |
| Schermata iniziale del Connect | Permette di scegliere tra l’app originale Monsieur Cuisine e Pro. | La comparsa del menu conferma il caricamento dell’interfaccia. La ricezione delle misure richiede una verifica a parte. |
| Lidlomix Pro | L’app, scritta in Rust, interroga un database SQLite locale per ottenere i risultati da mostrare sullo schermo. Il motore delle ricette gestisce la sequenza dei passaggi. | Il catalogo installato funziona offline. Per scaricare gli aggiornamenti serve una connessione a internet. |
| Telefono Android | Legge e verifica la ricetta in formato JSON, poi la invia al Connect abbinato tramite la rete Wi-Fi locale. | Il download dell’app e l’abbinamento utilizzano due codici QR distinti. La ricetta arriva come bozza. |
| Modulo Connect | Collega Pro all’hardware e fornisce il peso, la temperatura e lo stato del coperchio. | Per confrontare le prove servono il modello e le versioni dell’app originale (MC), di Pro e del modulo. |
| Programma di installazione USB e diagnostica | Il programma per Windows verifica la compatibilità e installa il pacchetto. La diagnostica registra anche i tentativi falliti. | Una volta scritti i file, occorre verificare il funzionamento dopo il riavvio. |

[Architettura dell’app](https://headlost.github.io/blog-lidlomix-pro/it/technika.html) · [Catalogo e importazione](https://headlost.github.io/blog-lidlomix-pro/it/poczatki.html) · [Cronologia delle versioni](https://headlost.github.io/blog-lidlomix-pro/it/aktualizacje.html)

**Versioni.** Pro e il programma di installazione USB condividono il numero di versione. Il modulo Connect, l’app per telefono e i database delle ricette hanno numerazioni indipendenti. L’aggiornamento di Pro dal robot lascia invariato il modulo Connect.

## Dalla ricetta al programma

1. **Preparazione.** Se usi ChatGPT, invii la foto o il testo a quel servizio. Controlla le quantità e salva la ricetta in formato JSON. Puoi consultare il catalogo installato senza ChatGPT.
2. **Trasferimento.** Il telefono abbinato invia la ricetta al Connect. Puoi controllarla tra le bozze sul robot. La ricezione del file non avvia alcun programma.
3. **Esecuzione.** Un’istruzione attende conferma. La pesatura distingue il valore previsto dalla ricetta da quello misurato. Ogni passaggio programmato ha le proprie impostazioni di durata, temperatura, velocità e senso di rotazione.

### Esempio di transizione tra stati

Il **peso da raggiungere è di 500 g**. La bilancia simulata indica 0 g dopo la tara e 500 g dopo l’aggiunta del carico. Cinque secondi dopo, il passaggio di pesatura è ancora aperto. La lettura rimane invariata dopo una pausa e la successiva ripresa. La conferma porta al programma successivo, che attende il comando di avvio. La velocità simulata del motore è ancora zero.

## Verifiche locali

**31 dicembre 2026 · Pro 0.33.3 · Windows.** Sono stati superati tutti i 31 test del motore delle ricette e cinque test selezionati dell’app. La tabella riporta alcuni esempi. Durante la prova di trasferimento, mittente e destinatario erano sullo stesso computer. Non sono stati usati né un telefono né un robot fisico.

| Caso | Risultato osservato |
| --- | --- |
| Incollare un blocco JSON valido e poi due blocchi insieme | L’app ha accettato la singola ricetta e rifiutato il contenuto ambiguo. |
| Omettere un’impostazione obbligatoria del programma | Il motore ha rifiutato il passaggio incompleto. |
| Inviare due volte la stessa ricetta | Nell’elenco è rimasta una sola bozza. Una volta rimossa dall’elenco, è stato possibile ricevere di nuovo la ricetta. |
| Usare dati di abbinamento errati, poi effettuare l’abbinamento corretto e inviare la ricetta | Il primo tentativo è fallito. Il secondo ha prodotto una bozza con foto, ingredienti e passaggi. |
| Confermare due volte la stessa istruzione | La prima conferma ha portato dal passaggio 1 al 2. La seconda ha lasciato la ricetta al passaggio 2. |
| Premere Stop alla fine di un programma | Dopo altri 30 secondi sull’orologio simulato, il programma successivo non si è avviato. |

## Risultati sui dispositivi

- **[B2 e C3 · Pro 0.24.0, Connect 0.23](https://headlost.github.io/blog-lidlomix-pro/it/lidlomix-pro-0-24-0.html).** Sul B2, Pro ha ricevuto i dati dalla scheda di controllo. In una delle prime prove sul C3 il conto alla rovescia procedeva con la lama ferma. In una prova successiva, la persona accanto al robot ha confermato cinque secondi di miscelazione e l’arresto del motore.
- **[Richieste di lettura del peso sul C3](https://headlost.github.io/blog-lidlomix-pro/it/lidlomix-pro-0-24-0.html).** Abbiamo misurato 60 intervalli tra le richieste prima della modifica e 60 dopo. La media è scesa da 641 a 120 ms. Più richieste possono restituire lo stesso valore. Questi dati non consentono di dedurre la precisione della bilancia o il tempo di risposta del sensore.
- **[USB e Pro 0.33.3, Connect 0.51](https://lidlomixpro.zakai.eu/it/#instalacja).** Per questa combinazione attendiamo ancora i risultati sui dispositivi fisici. Le osservazioni precedenti riguardano i singoli esemplari B2 e C3 provati. Il pacchetto Connect non supporta il modello Smart.

## Condividere un’osservazione

Sul [forum](https://headlost.github.io/blog-lidlomix-pro/it/spolecznosc.html) indica il modello, le versioni di MC, Pro e Connect, l’azione, il risultato previsto e quello effettivo. Descrivi separatamente ciò che mostrava lo schermo e ciò che hai osservato sul robot. Ometti numeri di serie, dati dell’account, nomi delle reti e codici QR. Invia i rapporti di diagnostica tramite lo strumento nell’area tester. Non allegarli alle segnalazioni pubbliche su GitHub.
