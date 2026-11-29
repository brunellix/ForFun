# Dungeon Master Pro

App web per il master di Dungeons & Dragons, regole 2024 (5.5). Si usa al tavolo da un solo dispositivo. I dati restano salvati nel browser.

## Moduli

| Modulo | Cosa fa |
| --- | --- |
| Campagna | Scheda campagna, gruppo, tono, linee e veli, regole della casa, sessioni con preparazione, appunti e diario |
| Personaggi | Vista del tavolo con CA, PF, percezione e intuizione passive di ogni PG; scheda con caratteristiche, TS, slot incantesimo, risorse, dadi vita, ispirazione eroica e note del master; riposi di gruppo |
| Combattimento | Tracker di iniziativa, PF, condizioni 2024, concentrazione, tiri salvezza contro morte, gruppo, costruttore di incontri con budget PE 2024 |
| PNG e mostri | Schede PNG con segreti, blocchi statistiche 2024 con editor, bestiario collegato agli incontri |
| Note e trame | Note collegate con `[[Nome]]`, trame con orologio di avanzamento e indizi |

L'app non tira mai i dadi: si tirano a mano e si inseriscono i risultati.

## Come aprirla

Apri `dungeon-master-pro.html` in un browser. È un unico file, senza installazione.

## Struttura dei file

```
dungeon-master-pro/
  README.md
  app/
  dungeon-master-pro.html   app completa, generata: non modificarla a mano
  shell.html                menu dei moduli e backup completo
  build.py                  rigenera l'app
  moduli/                   moduli adattati all'app, generati da build.py
campagna/campagna.html      sorgente del modulo Campagna
tracker/tracker-combattimento.html
png-mostri/png-mostri.html
note-trame/note-trame.html
personaggi/personaggi.html
```

Ogni modulo funziona anche da solo; Personaggi ha bisogno di una campagna salvata. `build.py` legge i sorgenti, applica le modifiche che li collegano tra loro (gruppo condiviso, bestiario negli incontri, navigazione) e scrive l'app.

## Rigenerare l'app

Dopo aver modificato un modulo o `shell.html`:

```
python3 app/build.py
```

Lo script si ferma con un errore se una modifica non trova più il testo su cui si applica.

## Dati

Ogni modulo salva in `localStorage` con chiavi che iniziano con `dmpro-`. Il pulsante "Backup completo" le esporta tutte in un testo JSON da conservare in un file, e le reimporta.

I blocchi statistiche di esempio sono tradotti dal System Reference Document 5.2 di Wizards of the Coast LLC, con licenza Creative Commons Attribuzione 4.0.
