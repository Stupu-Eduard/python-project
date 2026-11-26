# Motor de backtesting pentru strategii de trading

> Un motor care simulează și validează strategii de trading pe date istorice, incluzând costuri de tranzacționare și verificări automate de corectitudine.

## Cuprins rapid

| Fază | Titlu | Tehnologii & concepte cheie |
| :--- | :--- | :--- |
| **Faza 1** | Încărcarea datelor și indicatori tehnici | `Binance`, `Parquet`, `NumPy`, `pandas`, `SMA`, `EMA`, `RSI`, `MACD` |
| **Faza 2** | Reprezentarea strategiilor și generarea semnalelor | `JSON`, reguli `ȘI`/`SAU`, semnale buy/sell |
| **Faza 3** | Motorul de backtest (doar long, cu costuri) | Vectorizare `NumPy`, comision & slippage, Sharpe, drawdown |
| **Faza 4** | Motor de referință și teste de corectitudine | Backtester iterativ, strategii aleatorii, `pytest` |

---

## Faza 1. Încărcarea datelor și indicatori tehnici

- **Achiziția datelor:** Descărcarea lumânărilor istorice `BTCUSDT` pe intervalul `1h` din arhivele publice Binance și salvarea lor în format `Parquet`.
- **Curățare și validare:** Verificări de bază ale datelor — eliminarea duplicatelor, sortarea după timp și detectarea lumânărilor lipsă.
- **Indicatori tehnici:** Implementarea indicatorilor `SMA`, `EMA`, `RSI` și `MACD` cu `NumPy`/`pandas` și verificarea lor față de o bibliotecă de referință.

> **Rezultat funcțional:** Pentru setul de date descărcat se pot calcula toți indicatorii, cu orice parametri, iar valorile coincid cu biblioteca de referință.

---

## Faza 2. Reprezentarea strategiilor și generarea semnalelor

- **Definire declarativă:** Descrierea strategiilor ca reguli de intrare/ieșire într-un fișier `JSON` (ex.: `RSI(14) < 30 ȘI close > SMA(200)`).
- **Logică combinată:** Combinarea a cel mult 2 condiții folosind operatorii `ȘI` / `SAU`.
- **Generare semnale:** Generarea semnalelor de cumpărare/vânzare pornind de la definiția strategiei.

> **Rezultat funcțional:** O strategie descrisă în `JSON` produce o serie corectă de semnale de intrare și ieșire pe datele de preț.

---

## Faza 3. Motorul de backtest (doar long, cu costuri)

- **Simulare vectorizată:** Simularea pozițiilor pe baza semnalelor, în formă vectorizată (`NumPy`).
- **Costuri realiste:** Aplicarea costurilor de tranzacționare (comision și slippage, ca procent fix).
- **Metrici de performanță:** Calculul indicatorilor esențiali:
  - Randament total
  - Sharpe ratio
  - Drawdown maxim
  - Număr de tranzacții

> **Rezultat funcțional:** Orice strategie poate fi testată rapid, iar rezultatul este o curbă de capital și metricile de performanță, cu costurile incluse.

---

## Faza 4. Motor de referință și teste de corectitudine

- **Backtester de referință:** Implementarea unui backtester simplu, care parcurge datele lumânare cu lumânare.
- **Validare încrucișată:** Compararea rezultatelor acestuia cu cele ale motorului vectorizat, pe strategii generate aleator.
- **Testare automată:** Teste unitare cu `pytest` pentru indicatori, semnale și motor.

> **Rezultat funcțional:** Se demonstrează prin teste automate că motorul rapid dă aceleași rezultate ca motorul de referință.
