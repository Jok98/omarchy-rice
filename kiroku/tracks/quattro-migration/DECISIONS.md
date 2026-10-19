# Decisioni del track

<!-- kiroku:entry {"version":1,"id":"decision-quattro-stable-api","type":"decision","status":"active","links":[{"relation":"constrained_by","target":"constraint-rice-user-state"}]} -->
### Decisione: Usare la baseline stabile

Decision: Basare il porting sulle API e sui file di Omarchy 4.0.5 anziché sui cambiamenti successivi del ramo di sviluppo.
Rationale: Il percorso di migrazione del sistema attuale seleziona i pacchetti stabili 4.0.5-1.
<!-- kiroku:end -->

<!-- kiroku:entry {"version":1,"id":"decision-quattro-git-before-packages","type":"decision","status":"active","links":[{"relation":"constrained_by","target":"constraint-rice-milestone-boundary"}]} -->
### Decisione: Qualificare il fix Git prima dell'aggiornamento dei pacchetti

Decision: In M-03 correggere soltanto il riferimento del checkout installato da master a rc, verificarne il pull e predisporre il ripristino; eseguire aggiornamento completo e migrazione nel successivo M-04.
Rationale: Rc ha lo stesso tree della 3.8.5 installata, mentre l'anteprima rileva 354 aggiornamenti e una transazione di 370 pacchetti, inclusi kernel, bootloader e app desktop. Separare le due azioni consente un checkpoint concreto prima della modifica dei pacchetti.
<!-- kiroku:end -->

<!-- kiroku:entry {"version":1,"id":"decision-quattro-island-bar","type":"decision","status":"active","links":[{"relation":"constrained_by","target":"constraint-rice-user-state"}]} -->
### Decisione: Riprendere le tre isole nel clone utente della barra

Decision: Su richiesta dell'utente ripristinare tre sfondi arrotondati sul fondo trasparente mediante il clone ufficiale jok.bar, preservando moduli, pallini e interazioni di Quattro.
Rationale: Il porting iniziale manteneva le funzioni ma aveva perso lo stile CSS Waybar richiesto. Il clone è il meccanismo supportato per modificare la geometria della barra senza riscrivere il pacchetto di sistema.
Consequences: Il clone è riproducibile dalla repo; gli aggiornamenti futuri del suo motore richiedono confronto con la nuova baseline. Tailscale resta escluso e Apri progetto rinviato.
<!-- kiroku:end -->
