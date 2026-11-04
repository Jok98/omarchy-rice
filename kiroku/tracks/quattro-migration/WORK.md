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
Scope: Rifiniture, barra a tre isole, assetto LG/WIMAXIT/portatile e lock manuale conclusi nei task dedicati. Restano workflow e sospensione/ripresa, da avviare su nuova istruzione. Tailscale ed etichette workspace restano esclusi, Apri progetto rinviato.
Notes: Riavvio sul kernel linux-omarchy 7.2.8-9 verificato, NetworkManager e Wi-Fi wlp2s0 attivi. Ripristinato Super+Alt+Spazio; 58 combinazioni e cinque profili validi. Rifiniture approvate e ripristino delle tre isole conclusi, con fonte allineata. Assetto monitor e blocco manuale con password conclusi nei task dedicati. Restano workflow, sospensione/ripresa e adattamento del vecchio check-runtime.py al formato Lua e al nome dell'interfaccia. AUR escluso; Docker mantiene la nuova policy con sudo.

### Task: Ripristino del blocco schermo

Status: done
Completion: Soddisfatta: file PAM leggibile dalla shell, blocco sicuro confermato dal compositor e sblocco reale con password riuscito, senza modificare configurazioni personali.
Outcome: Il 2026-10-24 corretto il solo permesso di /etc/pam.d/omarchy-lock-password da 600 a 644, proprietario e contenuto ufficiale preservati. Causa: umask privato del wrapper di migrazione ereditato dall'helper root che crea PAM senza modo esplicito. Shell riavviata, passwordPam=true, lock sicuro e autenticazione PAM riuscita verificati; sblocco confermato dall'utente. 56 file protetti, 236 binding, finestre, monitor/workspace e barre preservati; configerrors vuoto. Prove private in STATE.md, nessun commit/push. Sospensione/ripresa non provata.

### Task: Assetto LG/WIMAXIT/portatile 5+3+2

Status: done
Completion: Soddisfatta: due esterni realmente attivi alla risoluzione corretta, LG sopra WIM e portatile a destra; workspace persistenti 1-5/6-8/9-10 sui monitor fisici corretti, shortcut e finestre preservati, parser/runtime validi, backup verificato. Segnale e framebuffer confermati nel driver, oltre al dato di Hyprland.
Scope: Profilo selezionato nella repo e nella home, cinque profili legacy conservati. Fix finale limitato al formato buffer di LG/portatile, nessuna GUI monitor o pubblicazione remota.
Outcome: Concluso localmente il 2026-10-24. Causa del fallback: allocazione DDB Intel con framebuffer CCS, rifiuto 242/211. XR30 su LG e portatile mantiene LG 3440x1440/60,019 Hz, WIM 1920x1080/60 e portatile 1080p/59,977 realmente attivi; la sola modifica al portatile non superava la riattivazione WIM. Quattro reload, due riattivazioni software WIM, un minuto senza errori DRM, GETFB2/modificatori, geometria e workspace 5+3+2 verificati. Cambiato un solo file, altri 56 protetti, 236 binding, quattro finestre e barra preservati. Parser dei sei profili e parità dei 58 shortcut superati; backup, restore dry-run e catena di rollback verificati. Log diagnostici tornati a 0, nessuna modifica persistente a kernel/driver, nessun commit/push. Boot e hotplug fisico successivi non qualificati; prove e backup in STATE.md.

### Task: Rifiniture desktop approvate

Status: done
Outcome: GitHub con icona ufficiale, launcher webapp ChatGPT rimosso e app desktop conservata; repo allineata ai 25 file gestiti e applicazione selettiva aggiunta. Ghostty 10 pt con conferma, configurazione validata; nessun terminale aperto durante l'applicazione. Superati 22 test, verifica dei 58 binding e cinque profili, backup e restore dry-run. Barra/pallini invariati, Tailscale escluso, Apri progetto rinviato. Dettagli e percorsi delle prove in STATE.md.

### Task: Ripristino della barra a tre isole

Status: done
Outcome: Clone utente jok.bar attivo con tre isole arrotondate, cattura su eDP-1 verificata e workspace centrati. Tutti gli 11 moduli presenti, pannelli calendario/audio aperti e chiusi, 236 binding e sei file protetti invariati; 29 file gestiti allineati. Superati 22 test, QML Qt 6, parità dei 58 binding e cinque profili. Backup con restore dry-run valido; necessario restart della shell per svuotare la cache del clone. Monitor esterno e click/scroll fisici non provati.

### Task: Pubblicazione su main

Status: done
Outcome: Pubblicati 37 file di configurazione, script, test e documentazione tecnica su Jok98/omarchy-rice main tramite connettore GitHub, commit cb796e127ad0beced2fa00968562c3453ea397ca. Tree e parent verificati, aggiornamento senza force, HEAD e origin/main locali allineati; file di lavoro preservati. Kiroku fu escluso dal primo commit dopo rifiuto automatico del tree completo; la successiva inclusione autorizzata e verificata è descritta nel task dedicato. I controlli desktop residui non fanno parte di questa pubblicazione.

### Task: Verifica e pubblicazione Kiroku

Status: done
Outcome: Inclusi su main i 17 Markdown e l'indice SQLite nel commit 7018edf9b269ab74d11ba50f82d449e96cfbbe2e tramite connettore GitHub, con autorizzazione esplicita dell'utente. Revisione completa, quattro percorsi personali normalizzati, tutte le 12 tabelle/celle testuali controllate, fonti e FTS corrispondenti ai Markdown, integrità valida e zero pagine libere residue. Nessuna credenziale, token, chiave privata, email o identificativo di rete rilevato. Tree e parent remoti verificati, HEAD/origin-main locali allineati e working tree pulito prima di questo checkpoint finale; nessun dato applicativo o archivio incluso.
