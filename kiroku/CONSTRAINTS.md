# Vincoli condivisi

<!-- kiroku:entry {"version":1,"id":"constraint-rice-user-state","type":"constraint","status":"active"} -->
### Vincolo: Preservare comportamento e dati dell'utente

Rule: Conservare shortcut personalizzate, profili monitor, configurazioni attive e modifiche Git preesistenti. Non correggere incidentalmente le ambiguità dei binding legacy.
Why: Il workflow quotidiano dipende dalle associazioni effettive e alcune sovrapposizioni sono intenzionali.
<!-- kiroku:end -->

<!-- kiroku:entry {"version":1,"id":"constraint-rice-milestone-boundary","type":"constraint","status":"active"} -->
### Vincolo: Separare preparazione e migrazione

Rule: Eseguire una milestone alla volta; prima del passaggio successivo attendere l'utente. M-02 ha preparato il porting isolato; M-03 autorizza backup e fix updater; M-04 richiede il checkpoint successivo prima della migrazione Quattro.
Why: Consente di valutare un risultato concreto prima di cambiare pacchetti, configurazioni della home o sessione desktop.
<!-- kiroku:end -->
