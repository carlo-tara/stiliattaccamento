---
name: stiliattaccamento-tarocchi
created: 2026-07-13
size: "928*1664"
seed: 42
prompt_extend: false
watermark: false
---

# Stile illustrazioni — Tarocchi attaccamento

Carte archetipali junghiane per i 12 profili di attaccamento. Full-bleed, senza cornici né testo.

---

## Style anchor (prompt base)

Full-bleed vertical mystical illustration, abstract surrealist painterly digital art, Jungian archetypal symbolism, soft pastel atmosphere with saturated tarot accents (gold, deep blue, coral red), central symbolic figure or scene, cosmic dreamlike background extending edge to edge, clean digital brushwork with soft gradients, non-photorealistic, welcoming and contemplative mood, composition fills entire canvas with no margins, no card layout, no playing card format

---

## Negative prompt

text, letters, numbers, roman numerals, typography, title, caption, banner, label, inscription, writing, watermark, signature, logo, autograph, border, frame, card border, white border, rounded rectangle, margin, padding, playing card layout, tarot card frame, Marseille card frame, card back, suit symbols, club symbol, gibberish text, letter-like shapes, numerical symbols, photorealistic, 3D render, anime, stock photo

---

## Palette

| Ruolo | Colore | Hex |
|-------|--------|-----|
| Ansioso | Rosa pastello | #e88a96 |
| Evitante | Viola pastello | #9d8bc4 |
| Sicuro | Verde pastello | #7fb89a |
| Oscillante | Arancione pastello | #ffc085 |
| Accento oro | Oro caldo | #d4a853 |
| Accento blu | Blu profondo | #3d5a80 |
| Accento corallo | Corallo | #e07a5f |

---

## Parametri ricorrenti

| Campo | Valore | Note |
|-------|--------|------|
| Aspect ratio default | 3:4 verticale | 928*1664 API, output 600*800 webp |
| Dettaglio | medio-alto | Simbolismo riconoscibile |
| Uso tipico | Profili, mazzo tarocchi, homepage | |

---

## Regole di coerenza

1. Mai usare parole "tarot card", "Marseille", "card layout" nei prompt soggetto
2. Illustrazione full-bleed: l'arte riempie tutto il canvas
3. Titoli e numeri arcana solo nell'HTML (figcaption), mai nell'immagine
4. Palette dominante per stile di attaccamento; accenti tarocchiani condivisi
5. Figure con volti minimalisti o silhouette; posture simboliche
6. Ispezione obbligatoria post-generazione per testo/cornici spurie

---

## Scope asset

| In scope | Fuori scope |
|----------|-------------|
| 12 file `public/images/profili-{stile}-{livello}-tarocchi.webp` | `archetipi-jung-tarocchi.webp` (illustrazione hub, non carta mazzo) |

---

## Post-generazione (QA)

Dopo ogni render, ispezionare prima della consegna:

| Artefatto | Azione |
|-----------|--------|
| Testo, numeri, watermark | Rigenerare |
| Cornice bianca/oro/lilla | Rigenerare con `--force` |
| Bordo sottilissimo ai margini | Retry (max 2); accettabile solo se non simula layout carta |

---

## Risposte onboarding (riferimento)

| Domanda | Risposta |
|---------|----------|
| Mood / atmosfera | Mistico, compassionevole, onirico |
| Tipo illustrazione | Surrealista painterly verticale full-bleed |
| Riferimenti visivi | Archetipi junghiani, tarocchi simbolici (non layout carta) |
| Cosa evitare | Testo, cornici, watermark, layout carta fisica |
| Contesto d'uso | 12 profili attaccamento, mazzo tarocchi wiki |
