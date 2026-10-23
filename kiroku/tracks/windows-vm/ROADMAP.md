# Roadmap Windows VM

### M-01: Liberare risorse locali e rendere utilizzabile Windows

Status: completed

Objective:
Arrestare Kubernetes locale e Gaikotsu e assegnare alla VM Windows 4 GiB effettivi e 4 vCPU.

Scope:
- Arresto del servizio k3s, dei suoi workload, del cluster k3d e della console Gaikotsu con database.
- Disabilitazione dell'avvio automatico dei componenti arrestati, conservando cluster, volumi e immagini.
- Modifica mirata del Compose Windows e avvio della VM esistente con il launcher webcam/microfono conservato.

Expected artifacts:
- Configurazione Windows aggiornata, backup amministrativo e stato runtime verificato.
- Contesto operativo nel presente track.

Dependencies:
- Autenticazione amministrativa del sistema e accesso al Docker locale.

Validation:
- k3s inattivo e disabilitato; nessun processo dei workload nativi ancora attivo.
- Container k3d e Gaikotsu fermi con restart policy no.
- Windows avviato; parametri QEMU verificati a 4 GiB e 4 vCPU, oltre ai valori del Compose.
- Launcher personale e voce Windows invariati; misura della memoria host disponibile.

Completion criteria:
- Le verifiche runtime confermano cluster arrestati e Windows configurato e avviato con le risorse richieste.

Risks:
- Dockur può ridurre la RAM effettiva se la memoria host disponibile è insufficiente: verificare QEMU dopo l'avvio.
- Una nuova esecuzione dell'installer Omarchy rigenera la voce desktop e può sostituire il launcher personale.

Outcome:
- Verificati k3s inattivo e disabilitato, zero processi nativi Kubernetes residui e tre container Gaikotsu/k3d fermi con restart policy no.
- Windows avviato con QEMU -m 4G e -smp 4,sockets=1,dies=1,cores=4,threads=1.
- Launcher personale preservato; memoria host disponibile circa 3,2 GiB con la VM accesa, zram in uso circa 8,7 GiB.

### M-02: Evitare il crash AAC e lo spegnimento causato dal client

Status: completed

Objective:
Forzare PCM per il microfono e lasciare la VM accesa quando il client RDP termina, mantenendo la webcam.

Scope:
- Modifica del solo launcher personale con backup e mantenimento di credenziali e risorse VM.
- Riconnessione del client dopo aver neutralizzato lo spegnimento del vecchio launcher, senza riavviare Windows.
- Diagnosi dei due crash FreeRDP e distinzione tra verifica tecnica e collaudo in chiamata.

Expected artifacts:
- Launcher personale aggiornato e backup; evidenze di verifica e stato del track.

Dependencies:
- M-01 completata e diagnosi dei core 163762/184128: SIGSEGV nel percorso AAC del microfono.

Validation:
- Eseguire la funzione launch_windows installata con dipendenze simulate e client exit 139: PCM presente, webcam presente, nessuna azione down.
- Verificare flag del nuovo processo FreeRDP e --keep-alive nel suo launcher.
- Verificare che il processo QEMU resti lo stesso durante la riconnessione.

Completion criteria:
- Configurazione persistente applicata e nuova connessione con PCM/keep-alive verificata senza riavvio della VM.
- Dichiarare separatamente il collaudo in chiamata, non automatizzato.

Risks:
- Il client già aperto usa le vecchie impostazioni: prima della riconnessione occorre fermare il solo vecchio launcher per evitare il suo down automatico.
- PCM evita il percorso AAC coinvolto nei core; la stabilità su chiamate ripetute va confermata nell'app Windows.

Outcome:
- Entrambi i core FreeRDP confermano SIGSEGV nel percorso AAC del microfono; il launcher Omarchy originale eseguiva down quando il client terminava.
- Launcher personale aggiornato con /microphone:format:1 e --keep-alive, mantenendo /dvc:rdpecam e delega al comando installato.
- Sette casi di verifica passati sulla funzione launch_windows installata con dipendenze simulate, compreso exit 139 senza down.
- Vecchio launcher terminato prima della riconnessione e richiesta down amministrativa residua annullata. Nuova finestra RDP visibile con PCM e keep-alive; processo QEMU 191180 e starttime 17288884 invariati.
- Il collaudo con chiamate ripetute nell'app Windows resta da eseguire; non è deducibile dalla sola verifica dei parametri.
