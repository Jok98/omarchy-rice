# Architettura

- `.config/` conserva i dotfile legacy Omarchy 3.
- `quattro/.config/` contiene il porting Lua e shell per Omarchy 4.0.5; i sei file condivisi sono selezionati esplicitamente in `script/apply_conf.py`.
- `script/apply_conf.sh` avvia l'applicatore Python: anteprima predefinita, rilevamento della generazione, backup con hash, copia dei soli file necessari e ripristino protetto.
- Hyprland carica i default Omarchy prima degli override personali; la selezione del profilo è in `quattro/.config/hypr/monitors.lua`.
- La shell conserva layout funzionale e tempi personali; il modulo QML workspace filtra per monitor. Il clone utente jok.bar riprende ora le tre isole arrotondate della vecchia Waybar, mantenendo i widget nativi Quattro.
- `script/arch_dev_conf.sh` delega l'upgrade a `script/lib/system_update.sh`: entrypoint Omarchy se disponibile, altrimenti aggiornamento completo Arch.
- `script/verify_quattro.py` usa una home temporanea e default Git della release per confrontare binding e regole monitor e invocare il parser Hyprland.
- Markdown in `kiroku/` conserva il contesto; `memory.sqlite` è il checkpoint derivato.
