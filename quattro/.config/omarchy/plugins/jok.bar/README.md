# Rice Islands

Clone utente di `omarchy.bar`, creato con `omarchy plugin clone omarchy.bar`
dalla release Omarchy 4.0.5-1. Mantiene il motore e gli stessi widget di Quattro;
non serve avviare Waybar.

La barra orizzontale ha tre sfondi arrotondati che seguono l'ampiezza effettiva
dei moduli, compresa l'espansione del tray. I workspace rimangono centrati sul
monitor. Dal CSS legacy: margini laterali 14 px, margine verticale 3 px,
padding laterale 9 px, raggio 14 px, sfondo del tema con alpha 0.92.
I widget mantengono l'altezza di 26 px; la superficie comprende i margini ed è
alta 32 px. `bar.transparent` controlla lo sfondo delle isole; `false` le mostra.
La disposizione verticale conserva il comportamento originale.

`Bar.qml`, `BarModel.js` e `manifest.json` sono gli unici file necessari del
clone. I widget e i servizi vengono caricati dal pacchetto tramite il registro
della shell. I file del pacchetto in `/usr/share/omarchy` non vengono modificati.

Il clone sopravvive agli aggiornamenti, ma il suo motore non riceve da solo
le modifiche successive di Omarchy. Prima di aggiornare la baseline, confrontare
`Bar.qml` e `BarModel.js` con la nuova release e riapplicare soltanto la geometria
delle isole, quindi verificare il caricamento e la resa sul desktop.
Per tornare alla barra originale: `omarchy plugin enable omarchy.bar`.

SHA256 del `Bar.qml` originale 4.0.5-1:
`a8f27b3d8f29f8b8c14a5e578ad0617e6035375ccab0178a28c435e80a2822f0`.
