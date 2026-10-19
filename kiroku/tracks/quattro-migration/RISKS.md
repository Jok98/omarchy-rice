# Rischi del track

- Il porting è stato applicato dopo lo script ufficiale. Non ripetere l'upgrade, che sovrascriverebbe gli entrypoint Lua; verificare prima l'anteprima e usare il backup dedicato se serve ripristinarli.
- Alcuni binding legacy sono ambigui (`unbindd`, tasto ALT isolato, Docker rimpiazzato da workspace 8): preservare il comportamento verificato e dichiarare le omissioni non azionabili.
- Tre isole ripristinate mediante il clone utente jok.bar della 4.0.5, verificate su eDP-1. Il motore del clone non riceve automaticamente i fix futuri del pacchetto: confrontare la nuova baseline e riapplicare soltanto la geometria. Il reload può conservare codice in cache; usare il restart ufficiale quando necessario e verificare il layer effettivo.
- Una verifica isolata non prova la resa grafica, il boot, il lock o il comportamento multi-monitor dopo la migrazione.
- Il percorso di upgrade deve prevedere backup della home e snapshot verificati; non ritenere sufficiente la presenza della repo.
- Quattro è avviato, migrazioni concluse e rete attiva; AUR resta escluso. Il vecchio check-runtime.py assume dispatcher legacy e wlan0, mentre la sessione usa callback __lua e wlp2s0: adattarlo prima del riuso, senza cambiare configurazioni per falsi negativi.
- I backup sono locali e gli snapshot catturano file di servizi in esecuzione; nessun export transazionale dei database o ripristino integrale provato. Lo stile a tre isole è allineato nella repo; future modifiche dal desktop richiedono anteprima prima della copia. Usare i gruppi selettivi e rispettare le guardie di restore.
- Le migrazioni lasciate pending dal primo processo senza terminale sono ora concluse con exit-code 0. Non interpretare l'exit-code storico del wrapper come stato corrente. Il file sorgente version è 4.0.0.alpha: leggere la release da pacman/omarchy version.
- Il rilancio generale AUR è stato rifiutato dalla revisione automatica perché aggiuntivo rispetto alla migrazione. Toolbox resta alla versione precedente; non aggirare il rifiuto con installazioni indirette.
- La nuova policy richiede sudo per Docker: l'accesso precedente senza sudo è root equivalente. Non ripristinare il gruppo senza una scelta esplicita dell'utente.
- La prima parità copriva solo i binding personali espliciti e non il default ereditato Super+Alt+Spazio, cambiato da Quattro. Ora incluso nel confronto di 58 combinazioni; non presumere equivalenza di tutti gli altri default ereditati senza verifica.
- Ghostty non era aperto durante le rifiniture: parser e valori effettivi sono verificati, comportamento visivo e conferma interattiva da osservare alla prossima apertura. La richiesta corrente non autorizza widget Tailscale, etichette workspace o Apri progetto.

- Repository GitHub pubblico: il primo tree contenente Kiroku è stato rifiutato dalla revisione automatica per contesto potenzialmente privato. L'utente ha successivamente autorizzato l'inclusione di Kiroku dopo verifica dei dati sensibili: controllare ogni nuovo checkpoint prima di renderlo pubblico e non includere archivi o profili con credenziali. Un blob del vecchio database è già stato creato ma non referenziato, come registrato in STATE.md.
