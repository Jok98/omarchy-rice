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

## Prossima azione
- Pubblicazione e verifica di Kiroku concluse; il ripristino delle tre isole è concluso; attendere istruzioni per il collaudo residuo di workflow/lock-suspend e display esterno in [STATE.md](STATE.md). Il vecchio check-runtime.py richiede adattamento a callback Lua e nome Wi-Fi. Non ripetere upgrade o riavvio; AUR escluso, Docker con sudo.

## Vincoli
- Rispettare [i vincoli condivisi](../../CONSTRAINTS.md).
- Preservare la selezione legacy del profilo monitor, ora inclusa nel commit pubblicato.
- Preservare stile a tre isole, moduli e pallini. Tailscale escluso e Apri progetto rinviato. Il clone va riallineato esplicitamente alle future modifiche upstream; nessuna estensione senza nuove istruzioni.

## Leggere se necessario
- [Stato](STATE.md), [lavoro](WORK.md), [decisioni](DECISIONS.md), [rischi](RISKS.md).
