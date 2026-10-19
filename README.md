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
