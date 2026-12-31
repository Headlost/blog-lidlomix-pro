[Polski](pl.md) · [English](en.md) · [Deutsch](de.md) · [Français](fr.md) · **Italiano** · [Español](es.md)

# Come funziona Lidlomix Pro

**[Sito di Lidlomix Pro](https://lidlomixpro.zakai.eu/it/)** · [Le origini del progetto](https://headlost.github.io/blog-lidlomix-pro/it/poczatki.html) · [Archivio delle versioni](https://headlost.github.io/blog-lidlomix-pro/it/aktualizacje.html)

Lidlomix Pro è un’app indipendente per alcuni modelli del robot da cucina Monsieur Cuisine Connect. Volevo seguire una ricetta del quaderno di famiglia con la stessa facilità di una ricetta già presente sul robot. Per farlo servivano sullo schermo le istruzioni e le impostazioni di ogni passaggio.

## Cosa succede all’accensione

Il Connect usa Android. Una schermata iniziale permette di scegliere tra l’app originale di Monsieur Cuisine e Pro. Entrambe sono installate sullo stesso dispositivo. Ho scritto in **Rust** l’interfaccia di Pro e il motore che guida la preparazione. Il motore ricorda a che punto sei e stabilisce se mostrare un’istruzione, la bilancia o un programma.

I modelli meno recenti del Connect hanno poca memoria. Per questo il catalogo è in un database **SQLite** locale. Quando cerchi una torta, l’app carica solo i risultati necessari per quella schermata. Le ricette salvate sono disponibili anche senza internet.

[I primi passi sul Connect B2](https://headlost.github.io/blog-lidlomix-pro/it/technika.html)

## Dal quaderno al catalogo

Puoi chiedere a ChatGPT di leggere una foto della pagina. In questo caso la foto viene inviata al servizio. Controlla ingredienti e quantità e salva la ricetta in un file **JSON**. Ogni passaggio può indicare tempo, temperatura, velocità e senso di rotazione. Pro può così mostrare le impostazioni all’apertura del programma.

L’app sul telefono Android controlla il file e lo invia al robot abbinato tramite la rete Wi-Fi locale. Il primo codice QR sul Connect serve a scaricare l’app, il secondo ad abbinare i dispositivi. La ricetta arriva come bozza da controllare e salvare. La ricezione del file non avvia alcun programma.

## Come Pro usa la bilancia

Il secondo passaggio della ricetta dei quadrotti dell’Avvento richiede **200 g di mandorle**. La quantità è indicata nella ricetta e compare subito sullo schermo. Il modulo Connect legge il peso misurato dalla bilancia. Dopo la tara la bilancia segna 0 g, mentre la quantità richiesta resta di 200 g.

[![Una delle prime prove sul Connect, con interfaccia in polacco. La bilancia segna 0 g e la ricetta richiede 200 g di mandorle.](../docs/media/connect-aktualne/wazenie.webp)](https://headlost.github.io/blog-lidlomix-pro/it/waga-i-przepisy.html#wazenie)

Quando confermi il peso, il motore della ricetta passa alla fase successiva. Al momento di mescolare, Pro mostra le impostazioni e attende che tu prema Avvio. Il modulo Connect fornisce anche la temperatura e lo stato del coperchio. Verifico direttamente sul robot come risponde al comando di avvio del programma.

## Installazione e aggiornamenti

Il programma di installazione USB per Windows verifica la compatibilità e installa il pacchetto. Condivide il numero di versione con Pro. Il modulo Connect, l’app per il telefono e i database delle ricette hanno versioni indipendenti. L’aggiornamento di Pro tramite Wi-Fi lascia invariato il modulo Connect.

[Verifica la compatibilità](https://lidlomixpro.zakai.eu/it/#instalacja) · [Guida USB](https://headlost.github.io/blog-lidlomix-pro/it/instalacja.html) · [Area tester](https://lidlomixpro.zakai.eu/it/#alfa)

## Come verifico il funzionamento

Sul computer posso verificare se un doppio tocco fa saltare un passaggio. Sul Connect confronto anche lo schermo con le misure della bilancia e il movimento del motore. I resoconti seguenti distinguono i due tipi di prova. Per il tuo modello consulta le informazioni sulla compatibilità sul sito del progetto.

**Monsieur Cuisine Connect · situazione al 31 dicembre 2026**

<details>
<summary>Prove sul computer ed esempi</summary>

**31 dicembre 2026 · Pro 0.33.3 · Windows.** Sono stati superati tutti i 31 test del motore delle ricette e cinque test selezionati dell’app. La tabella riporta alcuni esempi. Durante la prova di trasferimento, mittente e destinatario erano sullo stesso computer. Non sono stati usati né un telefono né un robot fisico.

| Caso | Risultato osservato |
| --- | --- |
| Incollare un blocco JSON valido e poi due blocchi insieme | L’app ha accettato la singola ricetta e rifiutato il contenuto ambiguo. |
| Omettere un’impostazione obbligatoria del programma | Il motore ha rifiutato il passaggio incompleto. |
| Inviare due volte la stessa ricetta | Nell’elenco è rimasta una sola bozza. Una volta rimossa dall’elenco, è stato possibile ricevere di nuovo la ricetta. |
| Usare dati di abbinamento errati, poi effettuare l’abbinamento corretto e inviare la ricetta | Il primo tentativo è fallito. Il secondo ha prodotto una bozza con foto, ingredienti e passaggi. |
| Confermare due volte la stessa istruzione | La prima conferma ha portato dal passaggio 1 al 2. La seconda ha lasciato la ricetta al passaggio 2. |
| Premere Stop alla fine di un programma | Dopo altri 30 secondi sull’orologio simulato, il programma successivo non si è avviato. |

Il **peso da raggiungere è di 500 g**. La bilancia simulata indica 0 g dopo la tara e 500 g dopo l’aggiunta del carico. Cinque secondi dopo, il passaggio di pesatura è ancora aperto. La lettura rimane invariata dopo una pausa e la successiva ripresa. La conferma porta al programma successivo, che attende il comando di avvio. La velocità simulata del motore è ancora zero.

</details>

<details>
<summary>Osservazioni sui robot e stato delle prove</summary>

- **[B2 e C3 · Pro 0.24.0, Connect 0.23](https://headlost.github.io/blog-lidlomix-pro/it/lidlomix-pro-0-24-0.html).** Sul B2, Pro ha ricevuto i dati dalla scheda di controllo. In una delle prime prove sul C3 il conto alla rovescia procedeva con la lama ferma. In una prova successiva, la persona accanto al robot ha confermato cinque secondi di miscelazione e l’arresto del motore.
- **[Richieste di lettura del peso sul C3](https://headlost.github.io/blog-lidlomix-pro/it/lidlomix-pro-0-24-0.html).** Abbiamo misurato 60 intervalli tra le richieste prima della modifica e 60 dopo. La media è scesa da 641 a 120 ms. Più richieste possono restituire lo stesso valore. Questi dati non consentono di dedurre la precisione della bilancia o il tempo di risposta del sensore.
- **[USB e Pro 0.33.3, Connect 0.51](https://lidlomixpro.zakai.eu/it/#instalacja).** Per questa combinazione attendiamo ancora i risultati sui dispositivi fisici. Le osservazioni precedenti riguardano i singoli esemplari B2 e C3 provati. Il pacchetto Connect non supporta il modello Smart.

</details>

## Condividere un’osservazione

Sul [forum](https://headlost.github.io/blog-lidlomix-pro/it/spolecznosc.html) indica il modello, le versioni di MC, Pro e Connect, l’azione, il risultato previsto e quello effettivo. Descrivi separatamente ciò che mostrava lo schermo e ciò che hai osservato sul robot. Ometti numeri di serie, dati dell’account, nomi delle reti e codici QR. Invia i rapporti di diagnostica tramite lo strumento nell’area tester. Non allegarli alle segnalazioni pubbliche su GitHub.

---

Il codice sorgente dell’app e del programma di installazione resta privato. Questa descrizione non definisce un’API pubblica.

[← Lidlomix Pro](../README.md) · [Sito di Lidlomix Pro](https://lidlomixpro.zakai.eu/it/)
