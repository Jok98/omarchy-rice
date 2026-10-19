# Lavoro

### Task: Analisi impatto

Status: done
Outcome: Confrontati repo, home, binding runtime, servizi e baseline stabile; identificati i rischi di porting.

### Task: Porting isolato della repo

Status: done
Outcome: Overlay Quattro, script protetti, documentazione e controlli completati; 16 test e verifica di equivalenza/parser superati. Nessuna modifica alla home.

### Task: Backup verificati e fix updater

Status: done
Completion: Backup di dati/configurazioni e snapshot verificati, riferimento Git riallineato e risultato dell'aggiornamento controllato.
Outcome: Snapshot root n. 10 e home read-only, archivio utente e boot verificati con prove di ripristino; tracking rc e pull riusciti con tree invariato. Pacchetti e migrazione rimandati a M-04 dopo anteprima di 370 pacchetti. Dettagli ed evidenze nello stato del track.

### Task: Migrazione e verifica del desktop

Status: ongoing
Completion: Aggiornamento nel percorso ufficiale, migrazione Quattro, porting applicato e qualificazione runtime/boot con limiti espliciti.
Scope: Rifiniture approvate già concluse. La nuova istruzione autorizza il ripristino visivo della barra a tre isole; mantenere pallini, moduli e interazioni. Tailscale ed etichette workspace restano esclusi, Apri progetto rinviato.
Notes: Riavvio sul kernel linux-omarchy 7.2.8-9 verificato, NetworkManager e Wi-Fi wlp2s0 attivi. Ripristinato Super+Alt+Spazio; 58 combinazioni e cinque profili validi. Rifiniture approvate e ripristino delle tre isole conclusi, con fonte allineata. Restano workflow/lock-suspend e adattamento del vecchio check-runtime.py al formato Lua e al nome dell'interfaccia. AUR escluso; Docker mantiene la nuova policy con sudo.

### Task: Rifiniture desktop approvate

Status: done
Outcome: GitHub con icona ufficiale, launcher webapp ChatGPT rimosso e app desktop conservata; repo allineata ai 25 file gestiti e applicazione selettiva aggiunta. Ghostty 10 pt con conferma, configurazione validata; nessun terminale aperto durante l'applicazione. Superati 22 test, verifica dei 58 binding e cinque profili, backup e restore dry-run. Barra/pallini invariati, Tailscale escluso, Apri progetto rinviato. Dettagli e percorsi delle prove in STATE.md.

### Task: Ripristino della barra a tre isole

Status: done
Outcome: Clone utente jok.bar attivo con tre isole arrotondate, cattura su eDP-1 verificata e workspace centrati. Tutti gli 11 moduli presenti, pannelli calendario/audio aperti e chiusi, 236 binding e sei file protetti invariati; 29 file gestiti allineati. Superati 22 test, QML Qt 6, parità dei 58 binding e cinque profili. Backup con restore dry-run valido; necessario restart della shell per svuotare la cache del clone. Monitor esterno e click/scroll fisici non provati.

### Task: Pubblicazione su main

Status: done
Outcome: Pubblicati 37 file di configurazione, script, test e documentazione tecnica su Jok98/omarchy-rice main tramite connettore GitHub, commit cb796e127ad0beced2fa00968562c3453ea397ca. Tree e parent verificati, aggiornamento senza force, HEAD e origin/main locali allineati; file di lavoro preservati. Kiroku resta locale dopo rifiuto automatico del tree completo; chiesta scelta esplicita sulla pubblicazione di note e database nel repository pubblico. I controlli desktop residui non fanno parte di questa pubblicazione.

### Task: Verifica e pubblicazione Kiroku

Status: ongoing
Completion: Tutte le note e il database controllati per dati sensibili, indice rigenerato dai Markdown verificati e inclusione su main tramite connettore GitHub, con tree remoto verificato e repo locale allineata.
Scope: L'utente autorizza esplicitamente anche Kiroku nel repository pubblico. Sono ammessi solo note di progetto curate e indice derivato; escludere archivi, profili di rete, credenziali, database Codex e dati browser.
