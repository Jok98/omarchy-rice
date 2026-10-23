# Stato Windows VM

## Ambito e risultato
- Intervento desktop locale autorizzato il 21 ottobre 2026: arrestare Kubernetes e incrementare le risorse Windows senza reinstallazione.
- Il notebook ha circa 16 GB di RAM e un i7-10510U con 4 core fisici e 8 thread.
- Il Compose iniziale conteneva già RAM_SIZE 4G e CPU_CORES 2; nello screenshot Windows vedeva circa 2,5 GiB. Il runtime Dockur può ridurre la RAM quando il sistema host è sotto pressione.
- Il Compose ora contiene RAM_SIZE 4G e CPU_CORES 4; QEMU è verificato con memoria 4G e topologia 4 vCPU, socket 1, core 4, thread 1.
- Windows è running e il normale controllo di disponibilità Omarchy è passato. La configurazione del disco resta 64G e viene riutilizzata la stessa installazione.

## Kubernetes e console locale
- k3s.service è inactive e disabled; tutti i processi dei suoi workload sono terminati con SIGTERM senza forzature.
- Sono fermi il nodo k3d Gaikotsu, gaikotsu-env-app-1 e gaikotsu-env-postgres-1; restart policy no per tutti e tre.
- Non sono stati eliminati cluster, volumi, database o immagini. La rete host e Tailscale non sono stati riconfigurati.
- Snapshot finale con Windows acceso: circa 3,2 GiB di memoria disponibile e 8,7 GiB di zram in uso. Sono misure del checkpoint, non valori permanenti.

## Webcam e microfono
- ~/.local/share/applications/windows-vm.desktop esegue uwsm app -- ~/.local/bin/omarchy-windows-devices launch, con il percorso assoluto del launcher nel file reale.
- Il launcher personale riattiva il microfono selezionato, sostituisce /microphone con /microphone:format:1 (PCM), aggiunge /dvc:rdpecam e passa --keep-alive al comando Omarchy installato.
- Credenziali e avvio VM restano gestiti da /usr/bin/omarchy-windows-vm. La HP HD Camera è un dispositivo USB 04f2:b669 e rdpecam è presente nel FreeRDP installato.
- Il 21 ottobre la nuova finestra RDP è stata verificata visibile con PCM e webcam, parent launch --keep-alive e microfono host non silenziato. QEMU ha mantenuto PID 191180 e starttime 17288884 durante la riconnessione: Windows non è stato riavviato.
- La chiusura del client lascia ora accesa la VM. Per spegnerla usare Windows oppure omarchy-windows-vm stop.
- L'uso effettivo dei dispositivi e la stabilità con chiamate ripetute nell'app Windows non sono stati verificati.

## Diagnosi crash e correzione
- Il 21 ottobre 2026 alle 11:41:51 e 11:59:43 CEST sono terminati con SIGSEGV i client FreeRDP 163762 e 184128, nel percorso audin PulseAudio -> freerdp_dsp_encode -> FFmpeg AAC. Il secondo core conferma codec aac, 44100 Hz, 2 canali.
- Il launcher del pacchetto spegneva poi la VM perché eseguiva down a ogni uscita del client. Le evidenze identificano il crash del client e il conseguente arresto VM; non provano un crash del sistema operativo Windows. Non sono emersi OOM kill nell'intervallo.
- PCM evita il percorso AAC presente nei due core; keep-alive impedisce l'arresto della VM in seguito all'uscita di RDP. Nessun file del pacchetto modificato.
- Verifiche passate: sintassi Bash, delega help e sette casi sulla funzione launch_windows installata con dipendenze simulate, inclusa uscita 139 senza down, inoltro PCM e webcam una volta sola.

## Ripristino e limiti
- Backup amministrativo del Compose e delle restart policy: /var/lib/omarchy/windows/backups/20261021T033010Z-resources/. Il Compose contiene credenziali: conservarlo privato.
- Backup della precedente voce desktop: ~/.local/state/windows-vm-devices/backups/20261021T030200Z/.
- Backup del launcher precedente alla correzione PCM/keep-alive: ~/.local/state/windows-vm-devices/backups/20261021T105412Z-pcm/.
- Avvio automatico dei cluster disabilitato; riprenderli richiede un'azione esplicita. Un futuro docker compose up di Gaikotsu può ripristinare le policy dichiarate dal suo progetto.
- L'integrazione webcam riguarda la voce Windows del menu e il launcher personale; il comando Omarchy originale invocato direttamente mantiene il comportamento del pacchetto.
- Le modifiche sono applicate alla configurazione locale; il track le documenta senza cambiare gli script di porting della repo.
