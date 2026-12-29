# StackEdge: Poker Trainer — Monetization & Core Game Plan

> **Purpose:** Single source of truth for **product positioning, core game loop, paywall design, pricing, coin economy, and growth** — with explicit **Whys** and **Mental Models** behind every decision.

---

## 1. Product Positioning (The Wedge)

- **Decision:** Position StackEdge as an **"Exploitative Poker EV Gym"** — *not* a play-money casino app and *not* a pure GTO solver clone.
- **Why:**
  - Play-money apps (WSOP, Zynga) monetize entertainment and variance; serious players don't pay for them.
  - Pure GTO tools (GTO Wizard) are intimidating and overpriced (\$50–\$150/mo) for live \$1/\$2 and micro-stakes players who actually lose money to **Calling Stations, Nits, and River Maniacs**.
  - Our blue-ocean wedge is **deliberate practice against human leaks** with instant `+EV / -EV` decision feedback.
- **Mental Models:**
  - **First Principles:** Players don't lose because they fail to memorize 200 solver sizings; they lose because they bluff calling stations, over-call river overbets, and don't fold to nits.
  - **Category Design / Willingness to Pay (WTP):** Framing as a *skill gym* justifies recurring subscription pricing (\$9.99–\$14.99/mo or \$29–\$49 founding pass). Framing as a *gambling app* destroys WTP.
  - **Second-Order Effect:** Keep Advantage Blackjack out of the primary Home screen / pitch so poker players never perceive the app as a gambling gimmick.

---

## 2. Core Game Loop & Retention Architecture

### The 3-Minute Habit Loop
1. **Trigger:** Player wants a fast warm-up before a session or on a commute.
2. **Action:** Click **20-Hand Leak Drill** (targeted spot: Calling Stations, Maniac Overbets, Nit Stealing, 20 BB Push/Fold) or **Play vs Bots**.
3. **Variable Reward (Decoupled from Luck):** The instant Hero clicks `FOLD`, `CALL`, or `RAISE`, a zero-latency **`+EV / -EV` micro-badge** fires based on pure math (Price % vs. Equity %).
4. **Investment:** Streak counter (`+EV Streak`), Boss Mastery progression, Archetype EV breakdown, and shareable PNG **Leak Report Card**.

- **Mental Models:**
  - **Kind vs. Wicked Learning Environments:** Poker is naturally a *wicked* environment (you can make a great call and lose to a river 2-outer). Separating **True Skill EV** from **Actual Chip Profit** turns StackEdge into a *kind* learning environment with honest feedback.
  - **Operant Conditioning / Dopamine Decoupling:** Rewarding mathematically `+EV` decisions *the millisecond they happen* builds profitable instincts instead of results-oriented tilt.
  - **Sunk Cost & Investment:** Tracking per-archetype EV mastery and streaks gives players a personal dataset they don't want to abandon.

---

## 3. Paywall Architecture (Freemium + High-Intent Gates)

### What Stays Free Forever (Top-of-Funnel Acquisition)
- Standard **6-Max Cash Sandbox** vs. recreational bots (`Mark`, `Dave`, `Marcus`, `Nora`, etc.)
- Core **HUD Assist** (Street, Price %, Outs/Win %, SPR)
- First **1 Targeted Leak Drill** (*Calling Station Value Extraction*) — full 20 hands
- Basic **`+EV / -EV` micro-badge** feedback
- Daily free coin claim & rewarded-ad refill

### What Sits Behind the Paywall (**StackEdge Pro**)
1. **All Targeted Leak Drills (Full Library):** Unlock *Maniac River Overbet Defense*, *Nit Blind-Stealing & Discipline*, *20 BB Short-Stack Push/Fold*, and future weekly drills.
2. **Adaptive Solver Pro Boss Table:** Unlock elite counter-exploiting bots (`Kenji`, `Elena`, `Chloe`) that adapt to the user's VPIP, PFR, and bluff frequency.
3. **Full Mentor & Deep Leak Report Card:** Full archetype EV breakdown, personalized leak diagnosis, and unlimited HD PNG scorecard exports.
4. **60-Second Pot Odds Blitz (Unlimited):** Free users get 1 blitz/day; Pro gets unlimited sprints with multipliers and leaderboards.
5. **VIP Table Themes & Cosmetics:** Monte Carlo, Emerald VIP Felt, Midnight Obsidian (optional via Coins or included with Pro).

- **Why These Exact Gates:**
  - Never paywall the *first* "Aha!" moment — let users feel the instant `+EV` badge and finish one real drill before asking for money.
  - Paywall **depth, mastery, and speed of improvement** (drills, boss bots, diagnostics), never basic table play.
- **Mental Models:**
  - **Value Metric Alignment:** Power users who care about winning real \$1/\$2 pots will happily pay for targeted drills and adaptive boss bots.
  - **Endowment Effect:** Letting users see their own Leak Report Card (with locked deeper insights blurred) triggers curiosity and willingness to unlock.
  - **Second-Order Effect (Churn Prevention):** Hard-blocking the core sandbox kills word-of-mouth and App Store ratings. Generous free sandbox + crisp Pro upgrades preserves 4.5★+ reviews and organic referrals.

---

## 4. Pricing Tiers & Coin Economy

### Subscription & Pass Options (Recommended)
| Tier | Price | Position | Why |
| :--- | :--- | :--- | :--- |
| **Free** | \$0 | Acquisition & habit building | Lets players experience `+EV` feedback and refer friends |
| **Pro Monthly** | **\$9.99 / mo** | Low-friction impulse upgrade | Cheaper than 1 buy-in at \$1/\$2 or a fraction of GTO Wizard |
| **Pro Annual** | **\$59.99 / yr** (~\$5/mo) | Anchor & LTV maximizer | 50% savings badge drives annual conversion |
| **Founding Pass (Pilot)** | **\$29 one-time** | 14-day validation offer | Tests real willingness to pay *before* building full backend |

### Virtual Coin Packs (Shop Tab — Cosmetics & Fast Refills)
| Pack | Coins | Price | Role |
| :--- | :--- | :--- | :--- |
| **Rewarded Ad** | +250 | Watch Ad | Monetizes free users without friction |
| **Starter Stack** | 1,000 | \$1.99 | Breaks the "first payment" barrier |
| **Grinder Stack** | 5,000 | \$4.99 | Most popular micro-pack |
| **High Roller** | 15,000 | \$9.99 | Anchored value (3x bonus) |
| **Whale Vault** | 200,000 | \$99.99 | High-value anchor for top spenders |

- **Mental Models:**
  - **Price Anchoring:** Showing **\$59.99/yr** next to **\$9.99/mo** (and **\$99.99** next to **\$4.99**) makes the middle tier feel like an obvious bargain.
  - **Micro-Commitment:** Getting a user to pay *once* (\$1.99 or \$29 Founding Pass) dramatically increases future LTV.
  - **Loss Aversion:** Bankroll/streak continuity gives coins real emotional utility without turning the trainer into pay-to-win.

---

## 5. Key Gameplay & UX Decisions Log

| Decision | Choice | Why & Mental Model |
| :--- | :--- | :--- |
| **Timer Ring Color** | Yellow → Red for Hero & Bots | Clear urgency signal (*attentional salience*); removed duplicate green ring to reduce visual clutter. |
| **Chip Bet Pills** | Pushed clear of opponent hole cards (`-108px`) | Preserves fast pattern recognition (*cognitive load reduction*); never hide card backs or board texture. |
| **Single Sound per Action** | `140ms` per-sound cooldown in `SoundFX` | Overlapping audio breaks tactile realism and causes fatigue (*sensory ergonomics*). |
| **Fold on Free Check** | Standard: disable when `toCall === 0` (optional trainer blunder mode) | Prevents misclicks in real play; optional `-EV` warning teaches beginners why checking is strictly better. |
| **PWA + GitHub Pages** | Single-file `index.html`, zero build step | Zero hosting cost, instant deployment, works on iOS/Android/iPad/Desktop until revenue justifies native wrapper. |

---

## 6. 14-Day Validation & Launch Roadmap

1. **Days 1–3 (Polish & Soft Gate):** Wire a lightweight **Pro Upgrade Modal** (previewing Pro features + Founding Pass email/waitlist or Stripe Payment Link) without locking the free sandbox.
2. **Days 4–7 (Proof Content):** Record a 45-second clip showing a 20-Hand Calling Station drill, instant `+EV` micro-badges, and the exported PNG Leak Report Card.
3. **Days 8–14 (Zero-Budget Distribution):** Share the free drill + scorecard format in poker Discords, live \$1/\$2 subreddits (value-first, no spam), and study groups.
4. **Decision Thresholds:**
   - **Plan A (Scale):** ≥10 paid Founding Passes (\$290+) → invest in Stripe/Supabase auth + native store packaging (Play Store / App Store).
   - **Plan B (Re-price / Reposition):** High signups/usage, 0 payments → run exit survey, tighten the paywall value proposition, test \$4.99/mo or drill-only bundles.
   - **Plan C (Pivot):** Low completion of the free 20-hand drill → fix onboarding/first-hand engagement before touching billing.
