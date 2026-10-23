# Windows VM e risorse desktop

## Missione
- Rendere utilizzabile la VM Windows di Omarchy con webcam, microfono e risorse adeguate, conservando installazione e dati.

## Stato attuale
- M-01 completed: Kubernetes locale e Gaikotsu sono spenti; l'avvio automatico è disabilitato.
- Windows è avviato con 4 GiB effettivi e 4 vCPU, verificati nel processo QEMU.
- M-02 completed: crash FreeRDP nel codec AAC diagnosticati; launcher personale con microfono PCM, webcam e --keep-alive.
- Nuova connessione verificata senza riavviare Windows; chiudere RDP lascia accesa la VM.

## Prossima azione
- Correzione applicata e verifiche tecniche concluse. Rimane il limite del collaudo con chiamate ripetute e dei dispositivi nell'app Windows, non eseguito da questa sessione.

## Vincoli
- Conservare disco Windows, volumi Kubernetes, credenziali e configurazioni estranee.
- Non avviare nuovamente Kubernetes o Gaikotsu senza una nuova richiesta dell'utente.
- Un nuovo avvio dell'installer Windows Omarchy può rigenerare la voce desktop personalizzata.

## Leggere se necessario
- [Stato operativo](STATE.md), [roadmap conclusa](ROADMAP.md), [decisioni](DECISIONS.md), [verifiche](WORK.md).
