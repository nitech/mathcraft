# MathCraft 🧮⛏️

**Matteoppgaver med Minecraft-tema for elever**

MathCraft er et Python-program som genererer multiplikasjonsarbeidsark med et spennende Minecraft-tema. Programmet lager 100 sider med matteoppgaver, hver side med 42 oppgaver organisert i 3 kolonner.

## ✨ Funksjoner

- **100 sider** med matteoppgaver
- **42 oppgaver per side** (1-10 × 1-10)
- **Minecraft-grafikk** fra graphics-mappen
- **Progressbar** som viser fremgang
- **Poengsum** for hver side
- **Oppsummering** av alle oppgaver på slutten

## 🚀 Kom i gang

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

## 📁 Prosjektstruktur

```
MathCraft/
├── mathcraft.py          # Hovedprogram
├── graphics/             # Minecraft-ikoner og grafikk
└── mathcraft_100sider.pdf # Generert output
```

## 🎯 Formål

MathCraft er designet for å gjøre matteøving mer engasjerende ved å bruke Minecraft-elementer som:
- Progressbar med Minecraft-blokker
- Themed oppgaver og utfordringer
- Visuell fremgangssporing

## 🔧 Tilpasning

Du kan enkelt endre:
- Antall sider (endrer `total_ark` variabelen)
- Oppgaver per side (endrer range i oppgave-genereringen)
- Minecraft-ikoner (bytt filnavn i `levels` dictionary)

---

**Laget med ❤️ for matte- og Minecraft-entusiaster!**
