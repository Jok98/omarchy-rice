# Porting e migrazione Quattro

## Missione
- Preparare la repo per Quattro preservando il comportamento personale.

## Stato attuale
- M-01/M-02/M-03 completate; M-04 in_progress, qualificazione dopo il riavvio da completare.
- Baseline di destinazione: Omarchy stabile 4.0.5, pacchetti `4.0.5-1`, verificati il 2026-10-19.
- Quattro 4.0.5-1 avviato sul nuovo kernel; NetworkManager/Wi-Fi attivi. Super+Alt+Spazio ripristinato al menu generale, con backup e controlli superati.
- Rifiniture approvate completate: GitHub e launcher ChatGPT, repo allineata, applicazione selettiva e Ghostty 10 pt con conferma; 22 test e backup verificati.
- Tre isole ripristinate su richiesta successiva: clone utente jok.bar, resa verificata su eDP-1, 29 file allineati e backup valido.
- Codice/configurazioni pubblicati via connettore GitHub su main cb796e1; Kiroku incluso su main 7018edf dopo autorizzazione esplicita e verifica di tutte le note e del database; percorsi personali normalizzati, nessun segreto rilevato.
- Assetto richiesto il 2026-10-23 concluso localmente il 2026-10-24: LG 3440x1440/60,019 Hz, WIM 1920x1080/60 e portatile 1080p/59,977 realmente attivi in DRM/sysfs. Il rifiuto DDB Intel è aggirato con XR30 su LG e portatile; 4 reload, 2 riattivazioni software WIM e un minuto senza errori DRM verificati. Workspace 5+3+2, 236 binding, quattro finestre e barra preservati; cambiato soltanto il profilo monitor.

- Blocco manuale ripristinato il 2026-10-24: corretto il solo permesso PAM da 600 a 644, shell riavviata e blocco sicuro/sblocco con password verificati e confermati dall'utente. Configurazioni, shortcut, monitor e barra preservati.

## Prossima azione
- Richieste monitor e blocco manuale concluse; prove e limiti in [STATE.md](STATE.md). M-04 resta aperta per workflow e sospensione/ripresa: attendere nuove istruzioni, senza ripetere migrazioni o riavvio. Conservare XR30 su entrambi LG e portatile; con nuovi monitor/cavi verificare anche DRM/sysfs.

## Vincoli
- Rispettare [i vincoli condivisi](../../CONSTRAINTS.md).
- Preservare i cinque profili legacy e gli shortcut; la richiesta del 2026-10-23 sostituisce soltanto la selezione attiva con il nuovo assetto fisico.
- Preservare stile a tre isole, moduli e pallini. Tailscale escluso e Apri progetto rinviato. Il clone va riallineato esplicitamente alle future modifiche upstream; nessuna estensione senza nuove istruzioni.

## Leggere se necessario
- [Stato](STATE.md), [lavoro](WORK.md), [decisioni](DECISIONS.md), [rischi](RISKS.md).
