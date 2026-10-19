# Roadmap Quattro

### M-01: Impatto verificato

Status: completed
Objective: Identificare gli effetti della migrazione sul comportamento personale.
Scope: Repo, configurazione attiva, script di upgrade e baseline stabile.
Expected artifacts: Risultati dell'analisi e stato verificato del track.
Dependencies: None.
Validation: Confronti di file, letture runtime Hyprland e indice pubblico dei pacchetti.
Completion criteria: Effetti e limiti di verifica comunicati all'utente.
Risks: Il monitor esterno non è collegato durante l'analisi.

### M-02: Repo pronta per Quattro

Status: completed
Objective: Preparare un porting verificabile senza cambiare il sistema attivo.
Scope: Shortcut Lua, profili monitor, input, shell/idle, configurazioni app e script di applicazione compatibili.
Expected artifacts: Overlay Quattro, script protetti, documentazione e controlli di regressione.
Dependencies: M-01.
Validation: Sintassi Lua/shell/JSON, confronto comportamentale dei binding e applicazione in home temporanee.
Completion criteria: Soddisfatti: 16 test di applicazione/restore e scelta upgrade; 57 combinazioni effettive equivalenti; regole equivalenti e parser Hyprland valido per tutti i cinque profili; sintassi Lua/shell/JSON/TOML/QML e selezione workspace per monitor verificate. Nessuna modifica alla home. La grafica nativa, lock/suspend, boot e display esterno restano in M-04.
Risks: API e resa reale di Quickshell richiedono una verifica successiva sul sistema migrato.

### M-03: Fix updater e backup verificati

Status: completed
Objective: Sbloccare l'updater e predisporre il ripristino del sistema.
Scope: Backup dati/configurazioni, snapshot e riallineamento del riferimento Git. Separare il pull Git dal successivo aggiornamento dei pacchetti, assegnato a M-04 dopo l'anteprima della transazione.
Expected artifacts: Evidenza di backup/ripristino, pull reale senza errore master e anteprima dell'aggiornamento dei pacchetti.
Dependencies: M-02 e istruzione dell'utente al checkpoint.
Validation: Archivio utente confrontato integralmente e cinque ripristini; snapshot home read-only e quattro ripristini; snapshot root n. 10 read-only senza cleanup; archivio boot confrontato, hash verificato e due ripristini; voce Limine presente. Pull rc riuscito, tree identico al precedente master, working tree pulito; desktop invariato.
Completion criteria: Soddisfatti: errore del riferimento master risolto e ripristino predisposto. Aggiornamento dei pacchetti e migrazione non eseguiti; ripristino completo e boot non provati.
Risks: Backup locali sul medesimo disco; snapshot dei file senza export transazionale dei database. Snapshot root esclude log/cache e sottovolumi delle immagini systemd, senza immagini elencate da machinectl/portablectl. Possibili altri errori dell'aggiornamento da verificare in M-04.

### M-04: Migrazione e comportamento qualificati

Status: in_progress
Objective: Portare il sistema a Quattro e verificare il workflow personale.
Scope: Migrazione e rifiniture approvate già eseguite: completare la qualificazione del desktop. La nuova richiesta riapre soltanto l'aspetto della barra: ripristinare tre isole arrotondate sul fondo trasparente, prendendo misure e colori dal CSS Waybar conservato. Mantenere moduli, ordine, pallini e interazioni attuali; usare un clone utente della barra Quattro senza modificare il pacchetto. Nessun widget Tailscale e nessun Apri progetto. Pubblicazione del porting e della documentazione tecnica su main completata tramite connettore GitHub; Inclusione pubblica di Kiroku completata dopo autorizzazione esplicita: 17 note revisionate, percorsi personali normalizzati e SQLite rigenerato/controllato, pubblicati insieme tramite connettore GitHub. Restano workflow/lock-suspend e display esterno. Non ripetere upgrade o riavvio; il rilancio generale AUR resta escluso.
Expected artifacts: Sistema Quattro e riscontri su shortcut, display, rete, lock e barra.
Dependencies: M-03 completata e istruzione dell'utente ricevuta il 2026-10-19; stabile 4.0.5-1 e 354 aggiornamenti riconfermati prima dell'esecuzione.
Validation: Esito del comando ufficiale e migrazioni pending, versione/pacchetti, parser Lua, applicazione e hash del porting, configurazione di rete e voce boot; dopo riavvio controlli runtime di shell, binding, rete, lock e display. Per le rifiniture già concluse: backup, launcher, isolamento e restore selettivo, parser Ghostty. Per le tre isole: backup e restore dry-run, sintassi QML, caricamento effettivo del plugin, cattura della barra e verifica dei tre sfondi separati, moduli/workspace/binding preservati. Per Kiroku: revisione completa, scansione credenziali e identificativi personali, corrispondenza di tutti i contenuti SQLite ai Markdown e integrità del database prima della pubblicazione; controllo di tree, parent e ref remoto. Prova fisica del monitor esterno quando disponibile.
Completion criteria: Parzialmente soddisfatti. Quattro 4.0.5-1 avviato su linux-omarchy 7.2.8-9, migrazioni concluse, NetworkManager e Wi-Fi attivi. Super+Alt+Spazio ripristinato, 58 combinazioni e cinque profili validi, altri binding invariati. Rifiniture autorizzate completate: GitHub corretto, webapp ChatGPT rimossa e app desktop preservata; 25 file della rice allineati, applicazione selettiva qualificata con 22 test, Ghostty 10 pt con conferma e parser valido, backup/restore dry-run superati. Successivo ripristino a tre isole completato: clone utente attivo, cattura verificata su eDP-1, 11 moduli e workspace centrati, calendario/audio operativi, 236 binding e sei file protetti invariati, 29 file allineati e backup con restore dry-run valido. Pubblicazione di 37 file sul main pubblico verificata: commit cb796e1, tree e parent corretti, riferimenti locali allineati e nessuna forzatura. Successiva inclusione autorizzata di Kiroku completata nel commit 7018edf: 17 note e indice SQLite verificati per dati sensibili, senza credenziali o identificativi personali rilevati e con riferimenti locali allineati. Restano qualificazione completa di workflow/lock/suspend e prova fisica del display esterno assente; nessun Ghostty aperto durante la modifica.
Risks: Il rollback richiede i backup verificati e deve rispettare modifiche successive. Il vecchio check-runtime.py va adattato a callback __lua e scoperta delle interfacce prima del riuso. Non duplicare upgrade o aggirare il rifiuto AUR; non normalizzare configurazioni estranee alla correzione richiesta.
