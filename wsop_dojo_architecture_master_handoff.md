# WSOP DOJO — SYSTEM ARCHITECTURE & AGENT HANDOFF SPEC

## 1. Project Overview & Core Philosophy
**WSOP Dojo** is a single-file, zero-dependency, client-side web application (`index.html`) designed as a high-leverage strategic training ground for **6-Max No-Limit Texas Hold'em** and **Advantage Blackjack**.
- **Target Devices:** iPad (iPadOS Safari/Chrome PWA) and Mobile Phones (Nothing Phone 1 / Android Chrome PWA) in **Landscape orientation**.
- **Core Philosophy (Positive Addiction & First-Principles Learning):**
  - Decouple dopamine/reward from short-term pot outcomes (variance/luck) and attach it to **True Skill EV** (mathematical decision accuracy: `Price % < Win Equity %`).
  - No spoon-feeding or cheating: Bots do not read Hero's hole cards, and Hero only sees observed metrics (`VPIP`, `PFR`) on nameplates plus mathematical telemetry (`Pot Odds / Price %`, `Outs / Rule of 2 & 4`, `SPR`).

---

## 2. File Structure (`C:\Games\Poker\`)
```text
C:\Games\Poker\
├── index.html          # Complete monolithic application (CSS + HTML + JS Engines)
├── manifest.json       # PWA Web App Manifest (standalone landscape, icon definitions)
├── sw.js               # Service Worker (required for Android Chrome PWA "Install" prompt)
└── Assets/
    ├── app-icon.png    # 512x512 PNG Home Screen icon (A♠ K♠ mortarboard)
    ├── Avatars/        # 15 bot portraits (.jpg): viktor, kenji, sarah, chloe, dave,
    │                   # bullets, mark, lisa, tez, elena, marcus, mateo, liam, nora, raj
    ├── Chips/          # stack-1.png .. stack-4.png (3D ceramic stack assets)
    └── Sounds/         # card-slide.mp3, card-fold.mp3, check-tap.wav, chip-clink.mp3,
                        # ui-tick.mp3, chip-raise.mp3, pot-win.mp3
```
*Note: GitHub Pages is case-sensitive (`Assets/`). Always use `.png` for PWA icons and avoid spaces in filenames.*

---

## 3. Modular Engine Breakdown (Inside `index.html`)
1. **`ASSET_MANIFEST` & `SoundFX` (Module 4):**
   - Hybrid audio engine: Attempts to play local `.mp3`/`.wav` clips from `Assets/Sounds/` and falls back cleanly to synthesized Web Audio API warm low-pass filtered sounds (`playSingleCard`, `playCheckTap`, `playChipClink`, `playFoldSwoosh`, `playRaiseSound`, `playWinChime`).
2. **`StateCheckpoint` (Module 1):**
   - Persists full game state, bankroll history, hand logs, and bot DNA evolution to `localStorage` under `WSOP_DOJO_MODULAR_STATE_V1`.
3. **`PokerEngine` (Module 2):**
   - Manages single 52-card deck dealing, hand evaluation (`evaluateHand`), street gatekeeping (`PREFLOP -> FLOP -> TURN -> RIVER -> SHOWDOWN`), and `executeBotAction()`.
   - **Bot DNA Engine (`L, A, S, D, α`):**
     - `L` (Looseness / VPIP), `A` (Aggression / Bet-Raise frequency), `S` (Suspicion / Stickiness), `D` (Deception / Bluff & Slow-play frequency), `α` (Learning Pace / Adaptation speed).
     - Includes positional multipliers (`BTN` vs `UTG`), light 3-betting (`A * D`), trapper slow-playing (`Chloe`), flop floating (`Mateo`), calling-station stickiness (`Mark`, `Dave`), and real-time counter-exploitation in `PlayerDossier.onHandEnd()`.
4. **`WSOPTableUI` (Module 3):**
   - Renders the 6-max oval felt, SVG countdown turn rings, 1–4 coin 3D ceramic chip stacks (`renderChipStack`), live outs calculator (`calculateLiveOuts`), and vertical raise drawer.
   - Includes `@media (max-height: 520px) and (orientation: landscape)` compact phone layout and `#portrait-rotate-lock` overlay when `body.in-table-mode` is active on portrait phones.
5. **`PostHandCoach` & `PlayerDossier` (Modules 5 & 6):**
   - Street-by-street EV audit, 13×13 preflop range visualizer, organic seat rotation (`RESERVE_POOL` of 10 additional bots when a bot busts or finishes a stint), and full AI-exportable Round Notation.
6. **`BankrollManager`, `BankrollAnalytics`, `DojoHomepage`, `DojoSettings`, `DojoLedger` (Modules 8 & 11):**
   - Global `$10,000` Vault shared between Poker and Blackjack, HTML5 Canvas multi-stream P&L chart, VIP Dojo Lounge landing screen, and Pot Odds / Rule of 2 & 4 Mental Math Gym.
7. **`BlackjackEngine` & `BlackjackUI` (Module 9):**
   - 1-to-8 deck shoe simulator with Hi-Lo Running Count (`RC`) and True Count (`TC`), 1–3 simultaneous spots, `21+3` & `Perfect Pairs` side bets, 3D hole-card flip/peek animations, and real-time Basic Strategy deviation alerts.

---

## 4. Strict Engineering Constraints for Autonomous Agents
1. **Single-File Architecture:** Keep all HTML, CSS, and JS consolidated inside `index.html` (alongside `manifest.json` and `sw.js`). Do not fragment into build tools or npm packages unless explicitly requested.
2. **Zero-Regression Checkpointing:** Before modifying `index.html`, always create a timestamped backup or Git commit so any broken JS syntax or CSS overlap can be rolled back immediately.
3. **Preserve Authentic User Voice & Visuals:** Keep the WSOP royal-blue/emerald-felt aesthetic, gold accents (`#f5b942`), and crisp tabular numerals.
4. **Cross-Device Compatibility:** Every new UI element must be tested against:
   - Desktop (`1920x1080`)
   - iPad Landscape (`1024x768` / `1180x820`)
   - Phone Landscape (`844x390` / `915x412`, `max-height: 520px`)