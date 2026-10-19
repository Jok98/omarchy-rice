# Porting a Quattro

Baseline: Omarchy 4.0.5 (`v4.0.5`, commit `94a8fbc`), pacchetti stabili `4.0.5-1` verificati il 2026-10-19. M-04 è in corso: migrazioni concluse, porting applicato e nuovo kernel avviato; NetworkManager e Wi-Fi attivi. Restano i controlli desktop completi. Stato operativo e ripresa nel track Kiroku quattro-migration.

## Comportamenti portati

- Workspace 1–10 su `Super+Q/W/Spazio/E/R/A/S/D/Z/X`, spostamento delle finestre con Shift e rimozione delle associazioni sostituite.
- Focus su Super+frecce; scambio finestre su Super+Alt+A/D/W/S; split su Ctrl+Spazio; floating su Shift+Spazio; pseudo su Alt+Shift+Spazio; Alt+Tab resta disabilitato.
- Avvio delle app e Alt+A per Codex conservati. Alt+D usa il menu app Quattro; Super+Alt+Spazio mantiene il menu generale ereditato da Omarchy 3; Super+B usa il nuovo toggle della barra.
- Caps Lock come Super, tastiera US, repeat rate 40 e delay 600 ms; dwindle e impostazioni del cursore conservati.
- Cinque profili monitor convertiti, mantenendo ordine delle regole, risoluzioni, posizioni, trasformazioni, mirror, workspace persistenti e `GDK_SCALE=1`. `hypr/monitors.lua` seleziona `narch_2m`, coerente con il working tree legacy.
- Screensaver dopo 1200 secondi e blocco dopo 1800 secondi.
- Ghostty mantiene font JetBrains Mono, opzioni e binding CSI-u di Shift+Invio e Alt+Shift+Invio; resta il terminale preferito. Le rifiniture approvate portano la dimensione a 10 pt e attivano la conferma di chiusura sui processi attivi.
- Branding, configurazione Fastfetch, mappe Neovim e impostazioni GTK sono inclusi nella selezione dei file condivisi. Fastfetch mostra `packaged` quando il runtime non è un checkout Git.

## Barra

La configurazione Quattro mantiene menu, orologio, uptime e indicatori a sinistra, workspace al centro e tray/Bluetooth/rete/audio/batteria a destra. Il modulo workspace filtra i workspace per il monitor della propria barra e mantiene i simboli `━`, `●` e `!`, il click e lo scroll.

Si riutilizzano i widget nativi per i pannelli di rete, audio, Bluetooth, calendario e aggiornamento. Le interazioni secondarie di questi widget seguono Quattro: ad esempio il calendario si apre con il click e il timezone picker con il click centrale, invece del vecchio click destro.

Lo stile a tre isole è ripristinato mediante il clone utente `jok.bar` della barra Quattro 4.0.5. I widget mantengono altezza 26 pixel e font base 12; la superficie trasparente è alta 32 pixel, con margini verticali di 3 pixel. Le isole seguono la larghezza dei moduli e riprendono dal CSS legacy i margini laterali di 14 pixel, padding orizzontale di 9 pixel, raggio di 14 pixel e sfondo del tema con alpha 0.92. `bar.transparent=false` mantiene visibili gli sfondi delle isole. Il CSS legacy resta conservato come riferimento.

Il clone usa il registro dei widget nativi, senza copie private di pannelli o indicatori. È salvato in `quattro/.config/omarchy/plugins/jok.bar/` e sopravvive agli aggiornamenti; le future modifiche del motore upstream richiedono però un confronto e un riallineamento espliciti. Il README del plugin descrive baseline e ritorno alla barra originale.

## Ambiguità legacy preservate

- `unbindd = ALT, V` non rimuoveva un binding: il porting conserva Alt+V senza inventare quella rimozione.
- `SUPER, ALT, C` registrava ALT come tasto e C come descrizione. Il porting non introduce una nuova associazione funzionante Super+Alt+C; entrambe le direttive non azionabili sono annotate nel Lua.
- Super+Shift+D rimane assegnato al workspace 8: l'associazione Docker precedente è rimossa dalla dichiarazione successiva, come nella configurazione attiva.
- Il profilo legacy `monitors.conf` contiene due regole per lo stesso monitor secondario. L'ordine è mantenuto anche nel profilo Lua `default`, senza correggerlo incidentalmente.

## Applicazione e verifiche

Il porting viene applicato dopo l'upgrade ufficiale, perché quest'ultimo copia sempre i propri entrypoint Lua. Durante M-02 copie e ripristini di prova sono avvenuti in home temporanee. In M-04 è stato applicato alla home: 25 file corrispondono alla repo e 21 file sostituiti hanno un backup verificato con restore dry-run. I file legacy personali sono preservati.

Prima di migrare il sistema: salvare configurazioni e dati attivi, includendo la modifica non committata a `hyprland.conf`, e verificare lo snapshot. Il backup applicativo dei dotfile ha un ambito più ristretto.

Dopo l'upgrade e l'applicazione: verificare parser e associazioni caricate, testare Caps Lock e workspace, collegare il monitor esterno, provare Ghostty/Codex, lock/suspend, rete e resa della barra. La prova fisica dei monitor e il riavvio non sono sostituibili con i controlli statici.

## Fix e preparazione del ripristino del 2026-10-19

Il checkout installato è passato da `master` a `rc`, con tracking `origin/rc`. Il pull reale con `--autostash --ff-only` termina correttamente. Il commit è `7e89cd20e213c1ba6e2f59c3a1ec1ed72ef7c1b0`; il tree `d60522b2347636fba9d970dc636b7cfcc45c3e04` è identico a quello della precedente installazione. Il ramo locale `master` è conservato. Per annullare soltanto questo cambio di ramo, con checkout pulito, usare `git -C ~/.local/share/omarchy switch master`.

La cartella privata di ripristino è `/home/jok/.local/state/omarchy-rice/backups/pre-quattro-20261019T104841/`:

- `user-config-and-omarchy.tar.zst`: configurazioni desktop selezionate, checkout Omarchy completo di Git e repo rice con lavoro non committato. Confronto completo dell'archivio superato; cinque ripristini in directory temporanea con hash identici. SHA-256 `579edae4d50bb13c6d8a86304c5e03cc0304e7c122f02540e0cbd384ea7773f6`.
- `home.snapshot`: snapshot Btrfs in sola lettura di `/home`, che è separato da root. Prova di copia/ripristino di quattro file con hash identici; presenza di progetti, documenti, configurazioni e dati Codex verificata.
- Snapshot root Snapper n. 10 creato in sola lettura, senza algoritmo di pulizia automatica; contenuto di due file di sistema confrontato e voce presente nel menu Limine.
- `boot.tar`: copia completa della partizione EFI confrontata con l'originale, hash verificato e due file ripristinati in una directory temporanea con hash identici. La copia iniziale è stata sostituita da quella verificata dopo il completamento dell'indicizzazione asincrona Limine.
- Inventari dei pacchetti e riferimenti Git, anteprima dell'aggiornamento ed evidenze di verifica nella stessa cartella.

Gli snapshot sono punti di ripristino locali sul disco attuale. Non risultano sottovolumi annidati nella home. Root esclude i sottovolumi separati di log/cache e quelli di immagini systemd in `/var/lib/machines` e `/var/lib/portables`; gli elenchi `machinectl` e `portablectl` sono vuoti. Gli snapshot conservano lo stato dei file: non sono stati eseguiti export transazionali dei database o arresti dei container. Il ripristino completo del sistema e il riavvio non sono stati provati.

Al checkpoint M-03 il sistema restava Omarchy 3.8.5, con 191 binding caricati, nessun errore Hyprland e hash invariati per binding e selezione monitor personali. La correzione verificava la fase Git dell'updater. L'anteprima rilevava 354 aggiornamenti e una transazione di 370 pacchetti, circa 3,90 GiB; aggiornamento e migrazione sono stati poi eseguiti in M-04.

## Stato M-04 prima del riavvio

Le migrazioni ufficiali sono concluse con exit-code 0 e nessuna pending. Quattro 4.0.5-1, Hyprland 0.56.2-4, Quickshell 0.3.2.r7.g2b4501a-1 e linux-omarchy 7.2.8-9 sono installati. Il parser riconosce la configurazione Lua personale come predefinita e non segnala errori; anche il greeter SDDM è valido. L'UKI coincide con l'hash BLAKE2b in Limine e contiene i parametri per il disco cifrato e il sottovolume root. NetworkManager e SDDM sono abilitati; tre profili Wi-Fi sono predisposti, con autoconnect ancora da provare dopo il riavvio.

La directory operativa `~/.local/state/omarchy-rice/backups/migration-20261019T111825/` contiene `preboot-verification.json`, il backup del porting e `menu-shortcut-fix.json`. Il vecchio `check-runtime.py` richiede adattamento ai callback Lua e alla scoperta dell'interfaccia di rete. Docker mantiene la nuova policy con sudo; AUR resta escluso dopo il rifiuto della revisione automatica e Toolbox rimane alla versione precedente.

## Riscontri dopo il riavvio

Avviato linux-omarchy 7.2.8-9, NetworkManager attivo e Wi-Fi wlp2s0 connesso. Super+Alt+Spazio è stato ripristinato al menu generale con override esplicito: in Omarchy 3 era un default ereditato, in Quattro è diventato il menu app. La verifica iniziale delle sole 57 associazioni personali non copriva questo cambiamento; ora il confronto include 58 combinazioni. Reload live senza errori, altri binding invariati e menu raggiungibile. La pressione fisica dei tasti e la qualificazione completa della barra/lock/suspend restano da osservare.

## Rifiniture approvate

Ripristinata la webapp GitHub con l'icona ufficiale a 560 pixel, installata come icona utente `github`; URL invariato. Rimosso soltanto il launcher della webapp ChatGPT, preservando l'app desktop di sistema. Il menu è stato aggiornato.

La prima rifinitura ha allineato la repo alla barra attiva senza riscrivere la home. La successiva richiesta dell'utente autorizza il ripristino delle tre isole descritto sopra; moduli e pallini restano invariati, Tailscale escluso e Apri progetto rinviato. L'applicatore accetta `--only hyprland`, `--only shell` e `--only terminal`, combinabili; il backup selettivo ripristina soltanto i file che contiene. Il gruppo shell comprende anche idle e plugin definiti nello stesso file della barra, come spiegato nel README.

Ghostty usa 10 pt e `confirm-close-surface=true`. Parser ed impostazioni effettive verificati; nessun processo Ghostty era aperto, quindi l'effetto visivo sarà alla prossima apertura. Superati 22 test, parità dei 58 binding e parser dei cinque profili; hash della barra, dei moduli workspace e delle scorciatoie attive invariati. I 25 file gestiti dal target Quattro coincidono con la home.

Backup delle rifiniture in `~/.local/state/omarchy-rice/backups/refinements-20261019T115613Z-z7pgt99u/`, con manifesto compatibile con `--restore`, verifiche e backup selettivo del terminale. Il restore dry-run è valido sia per l'insieme delle rifiniture sia per il solo terminale.

Il ripristino delle isole è verificato con una cattura del display eDP-1: tre sfondi separati, workspace centrati esattamente a x=960, tutti gli 11 moduli presenti. Calendario e audio si aprono e si chiudono tramite la shell. I 236 binding caricati e sei file protetti sono invariati; tutti i 29 file gestiti coincidono con la repo. Backup e restore dry-run validi in `~/.local/state/omarchy-rice/backups/bar-islands-20261019T121218Z-73_dx463/`. È servito `omarchy restart shell` perché il reload dei plugin conservava il codice precedente in cache. I controlli QML usano Qt 6; `qmlformat` generico nel sistema è Qt 5. Restano non provati il monitor esterno e le interazioni fisiche click/scroll. Il warning upstream sul `moduleName` readonly del modulo comando è presente anche nella barra originale.

## Riferimenti

- [Release Omarchy 4.0.5](https://github.com/omacom/omarchy/releases/tag/v4.0.5)
- [Entry point Hyprland della release](https://github.com/omacom/omarchy/blob/v4.0.5/config/hypr/hyprland.lua)
- [API shell della release](https://github.com/omacom/omarchy/blob/v4.0.5/docs/omarchy-shell.md)
- [Workspace rules Hyprland](https://wiki.hypr.land/Configuring/Basics/Workspace-Rules/)
