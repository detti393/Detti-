# Projektdateien der TikTok-Videos

| Ordner | Video |
|---|---|
| `dn/` | LAUF! Der Riesen-Döner kommt |
| `a8/` | Fahrprüfung auf der A8 – Der Blitzer hat aufgegeben |
| `su/` | Der böse Staubsauger |
| `a9/` | Fahrprüfung auf der A8, kurze Fassung „Schafft er den Termin?“ (`mk9.py`, `render9.py`) |
| `tv/` | Hilti-Passat beim TÜV (`mkt.py`, `rendert.py`) |
| `be/` | Silvester in Berlin – Warum jagen sie ihn? (`mkb.py`, `renderb.py`) |
| `bo/` | Polizei jagt Böller – Wann geht er hoch? (`mkbo.py`, `renderbo.py`) |
| `au/` | Ausnahmezustand – Kommt die Feuerwehr durch? (`mkau.py`, `renderau.py`, Musik: `musik3.py`) |
| `kl/` | Klo im Weltall – Wie baut man das? (`renderkl.py`, Ton: `kl/ton.py`, Stimmen schneiden: `stimme11.py`) |
| `p1/` | Hiltino vs. Passatino |
| `p2/` | Hilti-Passat gegen Airbus A380 |
| `p3/` | Silvester-Raclette, erste Fassung und Fassung ohne Stimmen |
| `p4/` | Silvester – Das Raclette hebt ab |
| `nj/` | Silvester – 2 Minuten bis Mitternacht, erste Fassung |
| `nj2/` | Silvester – 2 Minuten bis Mitternacht, aktuelle Fassung mit neuen Stimmen und neuer Musik (`stimme.py`, `musik.py`, `mkn2.py`, `rendern2.py`) |

Fertige Videos: Hiltino, A380, Staubsauger und Silvester-Mitternacht liegen in `videos/`, Döner, Blitzer und Raclette im Zweig `tiktok`.

## In jedem Ordner

- `dialoge.md` / `dialoge.srt`: Dialogtexte mit Zeiten, dazu die Szenenzeiten
- `ton/musik.wav`, `ton/effekte.wav`, `ton/musik_und_effekte.wav`: Tonspuren ohne Stimmen
- `set.js`: Szenen, Figuren und Kamera
- `ov1.js`, `ov2.js`: Untertitel und Einblendungen
- `tts.py`: Sprachaufnahmen, `tl.py`: Zeitplan, `audio.py`: Musik, Effekte und Mischung
- `web/`: fertig zusammengesetzte Szene (`main.js`), Baukasten (`kit.js`), Zeitplan (`tl.json`)

`p2/web/main.js`, `p2/tl.py` und `audio.py` im Hauptordner enthalten gemeinsame Teile, auf denen die meisten Videos aufbauen. `nj/` benutzt außerdem `a8/` und `p3/`. In `p1/` und `p2/` stecken Szenen und Untertitel direkt in `web/main.js`.

## Bilder neu rendern

Alle Befehle im Hauptordner starten. Nötig sind Node, Python mit Playwright (Chromium), ffmpeg und die Schrift Anton.

    (cd web && npm ci)
    for d in dn a8 su; do ln -sfn ../../web/node_modules $d/web/node_modules; done
    mkdir -p seg8 seg9 seg10
    (cd su/web && python3 -m http.server 8130) &
    python3 renders.py A A2 B

| Video | Zusammensetzen | Rendern | Port | Ausgabe |
|---|---|---|---|---|
| Blitzer | `mka.py` | `rendera.py` | 8128 | `seg8/` |
| Döner | `mkd.py` | `renderd.py` | 8129 | `seg9/` |
| Staubsauger | `mks.py` | `renders.py` | 8130 | `seg10/` |
| Silvester-Mitternacht | `mkn.py` | `rendern.py` | 8131 | `seg11/` |

Port und Ausgabeordner der älteren Videos stehen in `render2.py` bis `render5.py`. `p1/` hat ein eigenes `render.py`.

## Nicht enthalten

Stimmaufnahmen und Sprachmodelle (Supertonic 3 und Whisper über sherpa-onnx). `tl.py` und `audio.py` brauchen die Aufnahmen in `<ordner>/vo/`. Sie entstehen mit `tts.py`, wenn die Modelle unter `tts/` liegen.

## Echte Klänge (ab `a9/` und `tv/`)

`musik2.py` und `audio3.py` benutzen fremde, frei nutzbare Aufnahmen, die hier nicht mit abgelegt sind. Sie gehören entpackt nach `snd/x_<paket>/`:

- Instrumente: GeneralUser GS (npm `generaluser`), abgespielt mit `spessasynth_core`
- Geräusche, CC0: npm `game-sound-effects`, `@fastmotion/sfx`, `media-cut-workbench-sounds-sfx`
