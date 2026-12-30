# Omarchy Rice

Configurazioni personali per Omarchy 3.8.5 e porting preparato per Omarchy Quattro 4.0.5.

| Percorso | Contenuto |
| --- | --- |
| `.config/` | Configurazioni legacy, ancora usate dalla sessione Omarchy 3 |
| `quattro/.config/` | Override Lua e configurazioni per Quattro |
| `script/apply_conf.sh` | Anteprima, applicazione con backup e ripristino |
| `script/arch_dev_conf.sh` | Preparazione degli strumenti di sviluppo |
| `docs/quattro-migration.md` | Copertura del porting e verifiche ancora necessarie |
| `kiroku/` | Stato, vincoli e roadmap del progetto |

La barra Quattro riprende le tre isole arrotondate della configurazione legacy,
con moduli e pallini preservati. Il clone utente e le indicazioni per aggiornarlo
sono in [Rice Islands](quattro/.config/omarchy/plugins/jok.bar/README.md).

## Schermi attuali

Il profilo selezionato è [lg_wim_laptop](quattro/.config/hypr/monitor_profiles/lg_wim_laptop.lua).
LG è sopra WIMAXIT, con il portatile a destra di entrambi. Tutti usano scala 1.
I cinque profili precedenti sono conservati.

| Schermo | Configurazione | Workspace | Shortcut con Super |
| --- | --- | --- | --- |
| LG, principale (`DP-1`) | 3440×1440 a 60,02 Hz | 1–5 | Q, W, Spazio, E, R |
| WIMAXIT (`HDMI-A-1`) | 1920×1080 a 60 Hz | 6–8 | A, S, D |
| Portatile (`eDP-1`) | 1920×1080 a 59,98 Hz | 9–10 | Z, X |

Gli shortcut già presenti in [bindings.lua](quattro/.config/hypr/bindings.lua)
sono preservati; aggiungere Shift sposta la finestra al workspace corrispondente.
Il profilo riconosce LG e WIMAXIT per modello, così le associazioni workspace
seguono gli schermi quando si scambiano le porte. Il collegamento USB-C→HDMI di
LG restituisce estensioni EDID duplicate: il profilo usa il timing nativo a
60,02 Hz letto dall'EDID integro sulla porta HDMI e verificato sulla USB-C.
Il 2026-10-24 le tre risoluzioni native e i workspace persistenti 5+3+2 sono
confermati anche nel driver. Il fallback WIMAXIT a 1024×768 era causato
dall’allocazione DDB Intel con i framebuffer CCS: il profilo seleziona
`bitdepth = 10` su LG e portatile per usare buffer XR30 senza CCS; WIM resta XR24.
Quattro reload, due riattivazioni software di WIM e un minuto di osservazione
sono passati senza errori DRM. Il dato di Hyprland va sempre confrontato con
DRM/sysfs: in precedenza riferiva Full HD anche con l’uscita spenta. Boot e
scollegamento fisico successivi non sono stati provati.

## Server attivo a schermo spento

Il gruppo `server` è facoltativo e separato dai dotfile. Per reinstallarlo su
Omarchy 4, controlla l'anteprima e poi applica le regole di sistema.

```bash
./script/apply_conf.sh --only server
sudo ./script/apply_conf.sh --only server --apply
```

- [sleep.conf.d](etc/systemd/sleep.conf.d/90-omarchy-rice-server.conf) disabilita
  sospensione e ibernazione, incluse le modalità combinate.
- [logind.conf.d](etc/systemd/logind.conf.d/90-omarchy-rice-server.conf) ignora
  inattività, tasti di sospensione e chiusura del coperchio anche a batteria.
- La [regola udev](etc/udev/rules.d/90-omarchy-rice-server.rules) inibisce solo il
  pulsante modalità aereo HP identificato da `Wireless hotkeys` e `HPQ6001/input0`.

Restano invariati blocco con password, spegnimento dei display e arresto manuale.
Il PC consuma energia anche a coperchio chiuso. L'applicazione normale dei dotfile
esclude questo gruppo. Usalo da solo, senza opzioni per la home o i backup.

Lo script installa solo i tre file indicati sotto `/etc`. Salta i file identici
e si ferma prima di scrivere se trova contenuti diversi o collegamenti simbolici.
Ricarica logind e udev e applica la regola al pulsante HP se presente, senza
riavviare la rete. Per annullare, rimuovi solo gli override aggiunti dopo averne
verificato il contenuto. Le impostazioni precedenti torneranno al successivo avvio.

## Applicare le configurazioni

L'esecuzione senza opzioni mostra soltanto l'anteprima. La generazione è rilevata dalla versione Omarchy installata.

```bash
./script/apply_conf.sh
./script/apply_conf.sh --target quattro --dry-run
```

Dopo la migrazione a Quattro, controllare l'anteprima e applicare gli override:

```bash
./script/apply_conf.sh --target quattro --apply
```

Per applicare una parte della configurazione, scegliere uno o più gruppi. Anche qui l'anteprima è predefinita:

```bash
./script/apply_conf.sh --only terminal
./script/apply_conf.sh --only terminal --apply
./script/apply_conf.sh --only hyprland --apply
./script/apply_conf.sh --only shell --apply
./script/apply_conf.sh --only hyprland --only terminal --apply
```

`hyprland` include i file sotto `hypr/`; `terminal` include le configurazioni dei terminali e la preferenza XDG. `shell` include barra, moduli e impostazioni shell, compresi idle e plugin presenti in `shell.json`; su Omarchy 3 seleziona Waybar. GTK, Neovim, Fastfetch e branding restano nell'applicazione completa. Un backup selettivo ripristina soltanto i propri file; `--restore` non si combina con `--only`.

Lo script rifiuta di scrivere file Quattro su un sistema Omarchy 3 e viceversa. Per ogni applicazione crea un backup dei file sostituiti sotto `~/.local/state/omarchy-rice/backups/`, insieme a un manifesto con gli hash. I file condivisi sono selezionati esplicitamente: Quattro non riceve le vecchie configurazioni Waybar o Hyprland `.conf`.

Il porting si applica **dopo** lo script ufficiale di migrazione: l'upgrader installa sempre gli entrypoint Lua predefiniti e sovrascriverebbe quelli preparati in anticipo.

Per provare la copia senza toccare la home attiva, usare una destinazione temporanea:

```bash
./script/apply_conf.sh --target quattro --home /tmp/omarchy-rice-preview --apply
```

Per rivedere e poi ripristinare un backup, indicare la directory stampata dall'applicazione:

```bash
./script/apply_conf.sh --restore /percorso/del/backup
./script/apply_conf.sh --restore /percorso/del/backup --apply
```

Il ripristino controlla gli hash e si ferma se un file è stato modificato dopo l'applicazione. Il backup dei dotfile non sostituisce un backup dei dati o uno snapshot del sistema prima dell'upgrade.

## Verifica del porting

```bash
python -m unittest discover -s tests -p 'test_*.py' -v
python script/verify_quattro.py --upstream /percorso/al/checkout-omarchy --ref v4.0.5
```

La seconda verifica richiede un checkout Git con il tag `v4.0.5`: dopo la migrazione il vecchio checkout viene archiviato e `/usr/share/omarchy` contiene i file del pacchetto. Usa i default della release indicata in una home temporanea e invoca `Hyprland --verify-config`, senza aprire una sessione grafica. Per tutti i file QML preferisce il formatter Qt 6, perché il comando generico può essere Qt 5. La validazione isolata non qualifica il boot, l'aspetto della barra, il lock/suspend o il monitor esterno sul sistema migrato.

## Strumenti di sviluppo

`script/arch_dev_conf.sh` usa `omarchy update -y` quando Omarchy è disponibile; altrimenti usa l'aggiornamento completo di Arch. Se l'aggiornamento fallisce lo script si ferma prima di installare i pacchetti. `SKIP_UPGRADE=1` evita sia l'upgrade sia la sincronizzazione isolata dei database.
