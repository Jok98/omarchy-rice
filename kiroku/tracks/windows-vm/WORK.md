# Lavoro Windows VM

### Task: Inoltro persistente dispositivi

Status: done
Completion: La voce Windows usa il launcher personale e mantiene il canale webcam insieme al microfono.
Outcome: Launcher installato e analizzato da GIO; delega al comando Omarchy verificata. Il microfono selezionato è riattivato all'avvio Windows. Prova dei dispositivi nelle app Windows non eseguita.

### Task: Arresto completo Kubernetes locale

Status: done
Completion: Servizio nativo inattivo/disabilitato, nessun processo dei workload residuo e container Gaikotsu/k3d fermi senza riavvio automatico.
Outcome: k3s e workload nativi arrestati senza SIGKILL; tre container Docker fermati con restart policy no. Dati persistenti conservati.

### Task: Risorse effettive Windows

Status: done
Completion: Windows avviato sulla stessa installazione con 4 GiB e 4 vCPU verificati nel runtime.
Outcome: Compose aggiornato da 2 a 4 vCPU; QEMU conferma -m 4G e -smp 4. Avvio Omarchy completato, backup amministrativo conservato e launcher personale invariato.

### Task: Diagnosi e correzione crash FreeRDP

Status: done
Completion: Due core diagnosticati nel percorso AAC; launcher persistente con microfono PCM e --keep-alive, webcam conservata.
Outcome: Sintassi e sette casi sulla funzione launch_windows installata passati, incluso exit 139 senza down. Vecchio launcher e richiesta down residua neutralizzati; nuova finestra RDP con /microphone:format:1, /dvc:rdpecam e parent --keep-alive verificata. QEMU invariato durante la riconnessione. Stabilità in chiamata e funzionamento nell'app Windows non verificati.
