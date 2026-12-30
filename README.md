# Projektdateien der TikTok-Videos

| Ordner | Video |
|---|---|
| `dn/` | LAUF! Der Riesen-Döner kommt |
| `a8/` | Fahrprüfung auf der A8 – Der Blitzer hat aufgegeben |
| `su/` | Der böse Staubsauger |

Die fertigen Videos liegen nicht hier, sondern im Zweig `tiktok`, soweit sie dort schon hochgeladen sind.

## In jedem Ordner

- `dialoge.md` / `dialoge.srt`: Dialogtexte mit Zeiten, dazu die Szenenzeiten
- `ton/musik.wav`, `ton/effekte.wav`, `ton/musik_und_effekte.wav`: Tonspuren ohne Stimmen
- `set.js`: Szenen, Figuren und Kamera
- `ov1.js`, `ov2.js`: Untertitel und Einblendungen
- `tts.py`: Sprachaufnahmen, `tl.py`: Zeitplan, `audio.py`: Musik, Effekte und Mischung
- `web/`: fertig zusammengesetzte Szene (`main.js`), Baukasten (`kit.js`), Zeitplan (`tl.json`)

`p2/` und `audio.py` im Hauptordner enthalten gemeinsame Teile, die alle drei Videos benutzen.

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

## Nicht enthalten

Stimmaufnahmen und Sprachmodelle (Supertonic 3 und Whisper über sherpa-onnx). `tl.py` und `audio.py` brauchen die Aufnahmen in `<ordner>/vo/`. Sie entstehen mit `tts.py`, wenn die Modelle unter `tts/` liegen.
