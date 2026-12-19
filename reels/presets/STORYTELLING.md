# Storytelling "come lo intende l'utente" — regola fissa (dicembre 2026)

Per SCRIVERE i copioni del negozio usa la skill `.claude/skills/storytelling-negozio/` (dolori dei clienti,
recensioni vere, ganci, CTA); questo file è la regia del video.

Vale per TUTTE le linee (faceless, grezzi parlati, avatar) quando l'utente chiede un Reel "storytelling".
Esempio approvato come modello: `reels/progetti/storia_comparatore/` (copione scritto dall'utente, 7/12/2026).

## Cos'è (non è una pubblicità, è un racconto in seconda persona)
Si racconta **la vita quotidiana dello spettatore**, scena per scena, in seconda persona ("arriva la busta…",
"che fai? paghi"), finché si riconosce. Il negozio arriva SOLO dopo, come soluzione naturale, e alla fine.

## Arco narrativo (in quest'ordine)
1. **Momento quotidiano concreto** (gancio): l'oggetto/gesto che tutti conoscono — la busta nella cassetta,
   "o per i più moderni" la notifica della mail. Dettagli sensoriali, niente slogan.
2. **Numeri veri e specifici** che pesano: "Luce 139 €, gas 185 €… totale 324 €". Mai cifre tonde inventate.
3. **Reazione rassegnata**: "Che fai? Paghi. È ovvio." (domanda retorica + risposta secca).
4. **Tentativi falliti, uno dopo l'altro** (escalation): preventivi online → call center che dicono tutti cose
   diverse ("tutti hanno l'offerta migliore") → l'amico truffato → il negozio della grande compagnia con
   l'insegna luminosa che vuole solo vendere.
5. **La verità scomoda**: "Per loro sei un numero, un target aziendale."
6. **La resa**: "E allora? Rimandi."
7. **Peggioramento dal contesto reale** (attualità): guerra, termosifoni 3 ore al giorno, lavatrice alle 3 di
   notte… "ma le bollette sono sempre quelle".
8. **Svolta**: "Oggi hai l'alternativa" — si nomina la CATEGORIA prima del nome (un comparatore fisico,
   davvero indipendente, come quelli online ma senza call center).
9. **La persona, non il prodotto**: il proprietario, un consulente, un professionista — non un venditore.
   Valori: fa gli interessi del cliente, "un cliente contento è la sua migliore pubblicità", "non vende,
   consiglia", onestà anche contro il proprio interesse ("ti dice di non cambiare se non serve").
10. **Prova sociale**: recensioni Google 5 stelle; "nessun call center, nessuna chiamata, solo fiducia e
    rapporto umano".
11. **Rivelazione finale con il luogo**: "Questo negozio esiste. Se vivi a Livorno sei fortunato" + indirizzo
    con punti di riferimento (via Garibaldi 86, di fronte a Franza, accanto a Credipass).

## Tono e scrittura
- Seconda persona, frasi brevissime, ritmo parlato; domande retoriche; ironia leggera ("per i più moderni").
- Contrasto continuo "loro" (compagnie, call center, venditori) vs "lui" (consulente umano).
- Niente superlativi da pubblicità: la credibilità viene dai dettagli concreti e dall'onestà.
- Nessun nome di compagnie reali da denigrare: "la compagnia più famosa", "marchio famoso".
- Mai inventare testimonianze/recensioni presentate come vere: frasi di recensioni solo se reali (chiedere
  all'utente) o chiaramente generiche.

## Messa in scena (regia per l'algoritmo — l'occhio non deve mai fermarsi)
Ricavato riguardando i reference faceless fotogramma per fotogramma (4 fps). NON zoom/whip a caso: un PERCORSO.
- **Colonna che scorre**: ogni nuovo elemento (riga di testo, icona, grafica) entra SOTTO il precedente e tutta
  la colonna scivola verso l'alto (0,4 s, power3.out) per tenere l'ultimo arrivato al centro (~y 800). L'occhio
  scende sul nuovo elemento, la camera lo segue. A cambio pagina le righe vecchie escono verso l'alto con
  motion blur (stretch verticale) e la colonna si ricentra.
- **Lettere ad arco**: ogni lettera arriva dal basso-destra ruotando e si posa (stagger 15-35 ms), come una
  scritta "versata" sullo schermo; le parole forti "sbattono" (scala 2,2 → 1 con blur).
- **Linee tratteggiate che si disegnano** dall'oggetto al testo / da un oggetto al successivo: guidano lo sguardo
  nel punto in cui arriverà la prossima cosa.
- **Oggetti che entrano dai bordi** (auto da sinistra, pompa della benzina che sale, notifica dall'alto), icone
  che fanno pop con anello che pulsa; numeri che contano.
- **Viaggio di camera tra i blocchi** (richiesto dall'utente, 8/12/2026, dai reference): NIENTE taglio secco. A fine
  blocco l'ultima frase resta in scena e la camera la "porta via" (contenuto esce a -900 px in verticale o -1000 px
  di lato, 0,3 s power3.in, motion blur); il blocco nuovo arriva dal lato opposto (0,42 s power3.out). Si alternano
  discese verticali e panoramiche laterali (1 su 3 laterale); nei blocchi laterali anche i cambi pagina scorrono a
  sinistra. Lo sfondo cambia colore sotto al movimento (flash quasi nullo). È questo che "guida l'occhio".
- Dentro il blocco la camera deriva lentissima (scala 1 → 1,05, piccola rotazione).
- Pause della voce: accorciare quelle normali (~60%), lasciare quasi intere quelle di SUSPENSE (dopo "…", "?",
  prima delle svolte) — `accorcia_silenzi.py`.
- Brand: logo piccolo su card bianca in alto (non aggressivo), logo grande solo dove si presenta la soluzione,
  foto VERA del negozio nel finale.
- Implementazione pronta: `reels/progetti/storia_comparatore/build.py` (`build_scene`: stack + `letters()` + `conn`).
- Ogni frase ha la sua **micro-scena grafica** (busta, notifica, bolletta che si somma, timbro PAGATO, chiamate,
  chat dell'amico, insegna al neon, mirino, calendario, ticker ULTIM'ORA, bilancia, stelle, pin sulla mappa).
- La svolta cambia la luce (raggi caldi, oro): prima rosso (problema), poi verde/oro (soluzione).
- B-roll reale quando c'è: clip del negozio, insegna, bancone, bollette vere (chiedere all'utente) o scene AI.
- Durata: quella che serve alla storia; ritmo di lettura ~3,3 parole/s.

## VERSIONE APPROVATA "PERFETTA" (8/12/2026) — modello da replicare
Video: `reels/output/storia_comparatore/comparatore_finale.mp4` (77 s). Progetto: `reels/progetti/storia_comparatore/`.
Checklist da rispettare in ogni nuovo Reel storytelling:
1. **Durata ≤ 85 s**, ritmo rapido (WPS 4.2 senza voce; con voce le righe seguono `voce.words.json`).
2. **Voce ufficiale Gemini `Algieba`** (velocità 1.13), tutto il copione in UNA richiesta; poi
   `accorcia_silenzi.py` (pause normali al 60%, quelle di suspense quasi intere).
3. **Viaggi di camera** tra le scene (verticali + 1 su 3 laterali), lettere ad arco, colonna che scorre,
   linee tratteggiate grafica → testo, camera che deriva.
4. **Niente "finale" a metà video**: a metà solo una CTA discreta (pill "📍 a Livorno, in via Garibaldi").
5. **Logo** piccolo su card bianca in alto (`assets/logo.png`), logo grande solo dove si presenta la soluzione.
6. **Persona reale**: quando si parla del proprietario → foto dell'utente (`assets/proprietario.jpg`) nel badge.
7. **Prova sociale VERA**: sotto "5,0 ★★★★★" uno smartphone con lo screen recording delle recensioni reali
   (`assets/recensioni.mp4`, tagliare parti di altri negozi). Mai recensioni inventate.
8. **Finale**: foto vera del negozio (`assets/negozio.jpg`) + indirizzo, poi la camera scende sulla **CTA**
   "Passa a trovarci, oppure manda la bolletta su WhatsApp" + bottone verde WhatsApp **329 418 8563**,
   letta anche dalla voce (`assets/voce_cta.wav`), ~3,4 s di tenuta.
9. Musica soft generata (`assets/musica.mp3`, volume 0,12) sotto la voce.

## REGOLE AGGIUNTE (9-11/12/2026, Reel "La casa nuova" e "Il codice" approvati)
Progetti modello: `reels/progetti/storia_fibra/` e `reels/progetti/storia_codice/`
(`build.py` + `gfx_casa.py`/`gfx_codice.py` + `mix_sfx.py`).
- **Sequenza a 3 approvazioni**: copione in chat → voce → scene/animazioni/suoni in chat → montaggio.
- **Voce**: Algieba con il prompt italiano "doppiatore che racconta una storia vera a un amico" (v1). Una sola
  generazione per tutto il testo: non spezzare in parti con toni diversi (perde espressività). Una volta approvata,
  la voce **non si rigenera e non si accelera** nelle correzioni.
- **Silenzi**: pochi. Suspense solo su "…" e prima delle svolte; pause normali al 50% (min 0,22 s).
- **Suoni**: si devono sentire appena, mai coprire la voce (`SFX_GAIN = 0.12`). **Musica** di sottofondo leggera
  ma presente (`MUSIC ≈ 0.11-0.14` sul file musica.mp3 a -16 dB). Suoni nei momenti giusti: telefono che squilla,
  musica d'attesa, linea che cade, notifiche, timbri, ecc.
- **Sincronia**: ogni grafica e ogni suono partono sulla parola che li nomina (indice riga giusto in `T(L, i)`).
- Durata: fino a 85 s se la storia regge.
- Correzioni solo audio: **rimixa e rimonta l'audio sul video già renderizzato** (minuti) invece di rifare il render.
- Numeri lunghi a schermo in cifre ("474€") anche se la voce li dice per esteso.

## Regole apprese il 16-19/12/2026 (ADS festività + "Il prezzo della distrazione")
- **Durata: massimo 75 s.** Se la voce completa sfora: prima stringere le pause, poi atempo fino a ~1.15 (mai oltre), poi tagliare testo.
- **Struttura che tiene incollati** (richiesta di Mattia): Hook → Scoperta 1 → open loop → Scoperta 2 → open loop → Scoperta 3 → svolta → alternativa (le nostre offerte) → CTA con urgenza. Contatore 1/3 2/3 3/3 sempre a schermo.
- **Annunci con elenco** ("3 comunicazioni"): Mattia preferisce aprire con l'elenco annunciato, rinforzato da scritta "3 COSE DA SAPERE…", striscia BREAKING NEWS in alto (mai sulla testa) e un'icona animata a destra per ogni punto (lucchetto che si chiude, bomba "€", telefono che vibra).
- **Bollette reali**: usare i veri scontrini dell'energia ritagliati, riga chiave cerchiata in rosso; oscurare SEMPRE loghi/nomi operatori, PDR/POD, indirizzi, codici, numeri fattura, QR. Mai nel repo (gitignore).
- **Risparmio medio**: si può dire "circa X € l'anno per una famiglia di 3 persone" solo con calcolo prudente (2.800 kWh + 800 Smc, confronto della sola spesa di vendita, esclusi casi estremi) e nota a schermo "Stima… Il risparmio dipende dai consumi". I consumi di partenza non si dicono.
- **Offerte a voce**: con molte offerte leggere tutti i prezzi in fila veloce; quote fisse solo a schermo. Bollino "SCADE LUNEDÌ" / "PREZZO FISSO 🔒 NON CAMBIA".
- **Cartello finale: sempre la foto del negozio (assets/negozio.jpg)** + logo + indirizzo + WhatsApp + scadenza.
- **Voce**: per i faceless Mattia ha scelto Algieba con prompt "voce narrante dei Reel virali di Instagram: calda, piena di energia, ritmo veloce, sorriso nella voce". Mandare 4 campioni (Algieba, Puck, Laomedeia, Sadachbia) e far scegliere.
- **Cappello di Babbo Natale / oggetti "indossati"**: in 2D sembrano finti (rifiutato). Proporre filtro AR di Instagram/TikTok in ripresa, oggetto vero, o servizi AI a pagamento.
- **Facebook ADS**: contenuti chiave dentro il 4:5 centrale (y 285-1635) perché il feed ritaglia.
- **Velocità**: Mattia vuole il video in ~15 min; lavorare in parallelo (ritagli e scene mentre la voce si genera), rendering sempre con run_in_background, mai con "&".
- **Copioni scritti da ChatGPT**: sistemarli nella struttura sopra; spesso sono elenchi ("c'è chi… chi…") senza numeri: trasformarli in scoperte con un numero ciascuna.
