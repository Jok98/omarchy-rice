# Decisioni Windows VM

<!-- kiroku:entry {"version":1,"id":"decision-windows-vm-user-launcher","type":"decision","status":"active"} -->
### Decisione: Inoltro dispositivi nel launcher personale

Decision: Usare la voce desktop personale e un launcher in ~/.local/bin per riattivare il microfono selezionato, forzare /microphone:format:1, aggiungere /dvc:rdpecam e passare --keep-alive; delegare credenziali e avvio al comando Omarchy installato.
Rationale: L'utente richiede persistenza e ha autorizzato la correzione dei due SIGSEGV nel percorso AAC del microfono. PCM evita quel percorso; keep-alive impedisce che l'uscita del client spenga anche Windows, senza modificare file del pacchetto.
Consequences: L'inoltro si applica al menu Windows e al launcher personale; chiudere RDP lascia accesa la VM, da spegnere in Windows o con omarchy-windows-vm stop. L'installer Omarchy può rigenerare la voce desktop. La stabilità con chiamate ripetute richiede ancora collaudo nell'app Windows.
<!-- kiroku:end -->

<!-- kiroku:entry {"version":1,"id":"decision-windows-vm-stop-local-kubernetes","type":"decision","status":"active"} -->
### Decisione: Kubernetes locale spento per il lavoro con Windows

Decision: Lasciare k3s disabilitato e i container k3d/Gaikotsu fermi con restart policy no, conservandone i dati; usare Windows con 4 GiB effettivi e 4 vCPU.
Rationale: L'utente chiede di spegnere Kubernetes e assegnare più risorse a Windows su un notebook con circa 16 GB e memoria sotto pressione.
Consequences: I servizi locali Gaikotsu e i workload Kubernetes sono indisponibili finché non vengono riavviati esplicitamente; nessuna disinstallazione è stata eseguita.
<!-- kiroku:end -->
