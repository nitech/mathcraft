# MathCraft

**Matteoppgaver med Minecraft-tema for elever**

MathCraft er et Python-program som genererer multiplikasjonsarbeidsark med et spennende Minecraft-tema. Programmet lager 100 sider med matteoppgaver, hver side med 42 oppgaver organisert i 3 kolonner.

## Funksjoner

- **100 sider** med matteoppgaver
- **42 oppgaver per side** (1-10 × 1-10)
- **Minecraft-grafikk** fra graphics-mappen
- **Progressbar** som viser fremgang
- **Poengsum** for hver side
- **Reward-sider** hver 10. side med stort symbol i midten
- **Oppsummering** av alle oppgaver på slutten

## Minecraft-grafikk i prosjektet

MathCraft bruker autentiske Minecraft-ikoner fra graphics-mappen:

- <img src="graphics/dirt2d.jpg" width="20" height="20" alt="Dirt Block"> **Dirt Block** - Brukes i progressbar
- <img src="graphics/commandblock2d.jpg" width="20" height="20" alt="Command Block"> **Command Block** - Spesialfunksjoner
- <img src="graphics/minecraft_diamond.png" width="20" height="20" alt="Diamond"> **Diamond** - Verdifull ressurs
- <img src="graphics/minecraft_book.png" width="20" height="20" alt="Book"> **Book** - Kunnskap og læring
- <img src="graphics/minecraft_gold_block.png" width="20" height="20" alt="Gold Block"> **Gold Block** - Prestasjon
- <img src="graphics/minecraft_emerald.png" width="20" height="20" alt="Emerald"> **Spesiell belønning**

## Reward-system

Hver 10. side (side 10, 20, 30, osv.) er en spesiell **reward-side** som:
- Viser et stort Minecraft-symbol i midten av siden
- Har en spesiell overskrift med "🎉 REWARD! 🎉"
- Inkluderer en gratulasjonsmelding
- Beholder alle 42 matteoppgaver rundt symbolene
- Bruker gylne og oransje farger for å markere at det er en belønning

## Kom i gang

### Krav
- Python 3.x
- ReportLab bibliotek

### Installasjon
```bash
pip install reportlab
```

### Bruk
```bash
python mathcraft.py
```

Programmet genererer en PDF-fil: `mathcraft_100sider.pdf`

## Prosjektstruktur

```
MathCraft/
├── mathcraft.py          # Hovedprogram med reward-system
├── graphics/             # Minecraft-ikoner og grafikk
│   ├── dirt2d.jpg       # Dirt block for progressbar
│   ├── commandblock2d.jpg # Command block
│   ├── minecraft_diamond.png # Diamond item
│   ├── minecraft_book.png # Book item
│   └── [1000+ andre Minecraft-ikoner]
└── mathcraft_100sider.pdf # Generert output med reward-sider
```

## Formål

MathCraft er designet for å gjøre matteøving mer engasjerende ved å bruke Minecraft-elementer som:
- Progressbar med Minecraft-blokker
- Themed oppgaver og utfordringer
- Visuell fremgangssporing
- Reward-system med spesiell belønning hver 10. side

## Tilpasning

Du kan enkelt endre:
- Antall sider (endrer `total_ark` variabelen)
- Oppgaver per side (endrer range i oppgave-genereringen)
- Minecraft-ikoner (bytt filnavn i `levels` dictionary)

---

**Laget med ❤️ for matte- og Minecraft-entusiaster!**
