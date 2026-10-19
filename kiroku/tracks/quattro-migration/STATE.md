# Stato del track

M-01/M-02/M-03 completate; M-04 in_progress. Quattro 4.0.5-1 installato, migrazioni concluse e riavvio su linux-omarchy 7.2.8-9 verificato, NetworkManager/Wi-Fi attivi. Super+Alt+Spazio ripristinato. Rifiniture richieste completate: GitHub, rimozione webapp ChatGPT, repo allineata, applicazione selettiva e Ghostty 10 pt con conferma. Tre isole della barra ripristinate su richiesta successiva e verificate su eDP-1; qualificazione desktop completa ancora aperta.

Directory operativa: ~/.local/state/omarchy-rice/backups/migration-20261019T111825/.
Evidenze: resume-exit-code 0, preboot-verification.json con preboot_checks_passed true, reboot-request.json e menu-shortcut-fix.json con boot ID cambiato, rete attiva e correzione verificata. Stage: postboot-menu-shortcut-restored-runtime-qualification-pending. L'exit-code 1 del primo wrapper è storico: le migrazioni sono state completate nel terminale visibile. Il file sorgente version contiene 4.0.0.alpha; usare pacman/omarchy version per la release effettiva.

## Porting applicato

- Porting iniziale di 25 file (19 overlay e sei condivisi), 21 sostituiti con backup in porting-backups/20261019T094759Z-24hdatto e restore dry-run allora superato. Il porting iniziale non includeva la resa a tre isole; il successivo clone utente porta ora il totale a 29 file gestiti, tutti uguali alla home.
- Super+Alt+Spazio era ereditato dai default Omarchy 3.8.5 come menu generale; Quattro lo cambia in menu app. Aggiunto override esplicito nella repo e applicato soltanto bindings.lua. Backup aggiuntivo porting-backups/menu-shortcut-qmhib4i7 con restore dry-run valido; integrità dei backup iniziali conservata. Per un rollback completo rispettare le modifiche successive, che fanno scattare le guardie del restore.
- Runtime: un solo binding Super+Alt+Spazio con descrizione Omarchy menu, reload senza errori, ping del menu ok e metadati di tutti gli altri binding invariati. Alt+D continua a selezionare le app. Pressione fisica dei tasti non osservata.
- Hyprland scopre automaticamente ~/.config/hypr/hyprland.lua; il parser reale conferma config ok. Il profilo narch_2m è selezionato, solo eDP-1 è collegato.
- I file legacy personali non sono stati riscritti. La selezione preesistente in .config/hypr/hyprland.conf è preservata byte per byte ed è inclusa nel commit pubblicato. Ripristinato il piccolo hyprland.conf del tema nella state directory, come compatibilità prevista dall'upgrader: reload e configerrors della sessione corrente sono puliti.
- Qualificazione isolata sul nuovo Hyprland 0.56.2-4 aggiornata: sintassi Lua/shell/JSON/TOML/QML, 58 combinazioni (57 personali più il menu ereditato), cinque profili con regole equivalenti e parser valido. Il confronto iniziale delle sole 57 associazioni esplicite non copriva il cambiamento del default ereditato. Bootstrap/helpers/entrypoint/shell del pacchetto coincidono con v4.0.5.
- Caps Lock come Super, scaling 1, dwindle, idle 1200/1800 e Ghostty/CSI-u preservati. Applicatore e scelta updater: 22 test superati, inclusi sei casi aggiunti per isolamento e restore selettivo. Configurazioni e codice ora pubblicati su main; vedere la sezione Pubblicazione.

## Rifiniture richieste

- GitHub mantiene https://github.com/ e usa l'icona ufficiale PNG a 560 pixel, installata in ~/.local/share/icons/hicolor/256x256/apps/github.png tramite il comando Omarchy. Launcher valido e menu aggiornato; il validatore segnala soltanto il Comment uguale al Name nel template ufficiale.
- Rimosso il solo launcher ~/.local/share/applications/ChatGPT.desktop della webapp; /usr/share/applications/chatgpt.desktop invariato. Nessuna rimozione dell'app desktop o dei dati browser.
- Applicazione selettiva con --only hyprland, shell o terminal, ripetibile per combinare gruppi. Shell comprende barra, moduli, idle e plugin nello stesso file; GTK, Neovim, Fastfetch e branding appartengono alla copia completa. --restore ripristina il backup selettivo intero e rifiuta --only.
- Ghostty: font-size=10, confirm-close-surface=true, copia limitata al suo config. Parser valido e valori effettivi confermati; comando di reload riuscito, con zero processi Ghostty aperti. La resa sarà osservabile alla prossima apertura.
- Le prime rifiniture hanno preservato la barra. La richiesta successiva autorizza soltanto il ritorno allo stile a tre isole; moduli e pallini restano invariati, Tailscale escluso e Apri progetto rinviato.
- Backup: ~/.local/state/omarchy-rice/backups/refinements-20261019T115613Z-z7pgt99u/. before.json conserva le impronte iniziali, manifest.json consente restore delle modifiche, launchers-result.json e verification.json descrivono le verifiche. Backup terminale aggiuntivo in terminal-backups/20261019T120220Z-1mgynsmj. Entrambi i restore dry-run superati.

## Tre isole ripristinate

- Clone ufficiale di omarchy.bar creato con il comando Omarchy, salvato in quattro/.config/omarchy/plugins/jok.bar e attivo come jok.bar. Conserva Bar.qml e BarModel.js della 4.0.5 con sole modifiche geometriche; usa i widget del registro originale. Nessun file del pacchetto modificato.
- Tre sfondi arrotondati con colore del tema e alpha 0.92, margini laterali 14 px, padding laterale 9 px e raggio 14 px. Widget alti 26 px e font 12 preservati; superficie trasparente alta 32 px con margini verticali di 3 px. bar.transparent=false mostra gli sfondi delle isole.
- Cattura bar-after.png verificata visivamente su eDP-1; un solo layer omarchy-bar 1920x32, 11 moduli caricati e workspace centrati a x=960. Calendario e audio aperti e chiusi tramite IPC; shell risponde ok e configerrors vuoto. Tutti i 236 binding e sei file protetti invariati; tutti i 29 file gestiti coincidono con la repo.
- Superati 22 test, sintassi QML Qt 6, parità dei 58 binding e parser dei cinque profili. Il verificatore preferisce Qt 6 e copre tutti i QML: il qmlformat generico del sistema usa Qt 5 e non interpreta il motore della barra.
- Backup completo: ~/.local/state/omarchy-rice/backups/bar-islands-20261019T121218Z-73_dx463/. before.json, catture prima/dopo, manifest.json per cinque file e verification.json. Restore dry-run superato; copia intermedia del clone in overlay-backups/20261019T121458Z-mkyyol6q. Il manifesto completo ripristina la barra originale; rispettare le guardie sugli hash.
- La ricarica plugin conservava in cache il codice precedente; omarchy restart shell ha caricato il clone corretto. Warning readonly moduleName del modulo comando presente anche nello stock; non è stato corretto incidentalmente. Il clone non riceve automaticamente modifiche future del motore: confrontarlo con la nuova baseline prima di riallinearlo. Nessuna prova fisica click/scroll o monitor esterno, assente.

## Pubblicazione

- Su istruzione esplicita dell'utente, 37 file di porting, barra, script, test, documentazione tecnica, gitignore e selezione monitor preesistente sono pubblicati su Jok98/omarchy-rice main tramite il connettore GitHub. Commit cb796e127ad0beced2fa00968562c3453ea397ca, parent 1c41830bdf69034868d93ead5e9dc1b442b33182, tree 449c9b861dcb997ab08b53a47d742b4f034a6a99 identico alla proposta locale; aggiornamento ref con expected_sha e force=false.
- HEAD e origin/main locali allineati al commit remoto verificato. Git ha scaricato il solo oggetto pubblico tramite HTTPS per l'allineamento locale; nessuna pubblicazione via SSH e nessuna modifica alla sua configurazione. File di lavoro preservati; la prima pubblicazione non comprendeva kiroku/.
- La revisione automatica ha rifiutato il primo tree di 55 file perché comprendeva kiroku/memory.sqlite e note operative potenzialmente private per il repository pubblico. Alternativa approvata: escludere interamente kiroku/. L'utente ha poi autorizzato esplicitamente l'inclusione pubblica di Kiroku, subordinandola alla verifica dei dati sensibili.
- Prima del rifiuto del tree, il connettore aveva già creato il blob SQLite cb7d5617471a718a1b15267a12f9c8a253cef8f7; nessun commit lo referenzia. Non affermare che il database non sia mai stato trasferito. Quel blob è precedente alla revisione corrente; il nuovo indice deve essere rigenerato dai Markdown controllati.
- Verifica precedente alla pubblicazione: 22 test, parità di 58 binding, cinque profili e controlli Lua/shell/JSON/TOML/QML superati. Il commit e gli hash remoti sono i riferimenti durevoli della prima pubblicazione. M-04 resta in_progress per il collaudo desktop residuo, senza nuove migrazioni o reboot.

## Verifica di Kiroku per il repository pubblico

- Autorizzazione esplicita ricevuta per pubblicare note e database, con controllo dei dati sensibili. Revisione completa delle 17 note: nessuna credenziale, chiave privata, token, email o identificativo di rete rilevato; quattro riferimenti al percorso della home personale convertiti in ~ per renderli portabili.
- Verificate tutte le 12 tabelle del database e oltre 1300 celle testuali: i contenuti indicizzati sono ricostruibili dai 17 Markdown, le fonti e gli hash coincidono, estratti e FTS non contengono dati aggiuntivi. integrity_check=ok, zero pagine libere residue e nessun sidecar o file estraneo. Nessuna credenziale o identificativo personale rilevato dopo la normalizzazione dei percorsi. Il pacchetto comprende soltanto 17 note curate e l'indice rigenerato; nessun profilo Wi-Fi, archivio, database Codex o dato browser.
- Inclusione pubblica completata nel commit 7018edf9b269ab74d11ba50f82d449e96cfbbe2e, parent cb796e127ad0beced2fa00968562c3453ea397ca e tree ed3d41607777bfb92cd98975f295a25711ca3776 verificati sul remoto. HEAD/origin-main locali allineati e working tree pulito prima del checkpoint finale; tutte le operazioni remote eseguite tramite connettore GitHub. Questo checkpoint aggiorna solo il resoconto e l'indice, ricontrollati prima della pubblicazione. I controlli desktop residui di M-04 non sono riaperti.

## Rete e avvio

- NetworkManager 1.58.1-2 attivo dopo il riavvio e Wi-Fi wlp2s0 in stato 100 connected; il vecchio nome wlan0 non esiste più. SDDM abilitato, systemd-networkd disabilitato. Tre profili PSK convertiti, nessuno non supportato; credenziali non stampate. Non cambiare la rete per un falso negativo del controllo che assumeva wlan0.
- Quickshell 0.3.2.r7.g2b4501a-1 installato. Il nuovo kernel linux-omarchy è 7.2.8-9; presente anche linux 7.2.11.arch1-1. Nessuna transazione pacman in corso.
- UKI Omarchy verificata: kernel/initrd presenti, versione corretta, parametri cryptdevice/root mapper/subvol @/rw e hash BLAKE2b identico alla voce Limine. La selezione predefinita 2 corrisponde a linux-omarchy; voce di ripristino snapshot root n. 10 presente.
- Sessione SDDM omarchy.desktop presente nel percorso locale incluso nei default SDDM; autologin seleziona quella sessione. Il file greeter legacy referenziato esiste ed è valido nel nuovo parser; anche il sostituto Lua del pacchetto è valido. Nessun reset SDDM necessario.

## Vincoli operativi

- Non rilanciare upgrade o migrazioni già concluse. Il vecchio checkout è archiviato in ~/.local/share/omarchy.omarchy-upgrade-to-quattro.20261019112053.bak; l'overlay temporaneo è servito per la sessione legacy prima del riavvio. Il sistema nuovo usa /usr/share/omarchy.
- Il rilancio generale AUR è stato respinto dalla revisione automatica perché aggiuntivo e non specificamente autorizzato. Toolbox resta 3.7.2.87231-1; non installare indirettamente il pacchetto compilato e non aggirare il rifiuto.
- La migrazione di sicurezza ha rimosso il gruppo Docker dall'account. Rimane la policy Quattro con sudo; la domanda facoltativa sul ripristino dell'accesso precedente non ha ricevuto risposta al checkpoint. Non ripristinare privilegi root equivalenti senza autorizzazione esplicita.

## Ripristino e prossima verifica

Backup M-03: ~/.local/state/omarchy-rice/backups/pre-quattro-20261019T104841/. Archivio utente confrontato integralmente e cinque restore di prova; snapshot home read-only con quattro restore; root Snapper n. 10 read-only senza cleanup e voce Limine; archivio EFI confrontato con hash e due restore. M-04 ha aggiunto uno snapshot home immediatamente prima dell'upgrade e una copia privata dei profili iwd.

I backup sono sul medesimo disco; snapshot dei file senza export transazionale dei database o arresto dei container. Ripristino integrale non provato. Root esclude log/cache e i sottovolumi delle immagini systemd, senza immagini elencate al backup.

Su nuova istruzione, proseguire con workflow, tastiera e lock/suspend; il monitor esterno è assente. Il vecchio check-runtime.py assume dispatcher legacy e wlan0: prima di riutilizzarlo adattarlo ai callback __lua e alla scoperta delle interfacce. Il confronto semantico di 58 binding è statico con gli helper stabili; il controllo live di questa correzione confronta caricamento e metadati. Usare l'istanza corrente da hyprctl instances: la variabile d'ambiente del processo Codex può riferirsi alla sessione precedente. La barra riproduce ora le tre isole richieste; la resa è stata osservata sul solo eDP-1.
