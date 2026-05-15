# 📈 Trading Journal CLI

A command-line application to log, manage, and analyze your trades using a PostgreSQL database.

---

## 🗂️ Project Structure

```
├── main.py          # CLI entry point and menu loop
├── crud.py          # Create, Read, Update, Delete operations
├── analytics.py     # Trade performance calculations
├── db.py            # Database connection handler
└── schema.sql       # PostgreSQL table definition
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python 3** | Core programming language |
| **PostgreSQL** | Relational database to persist trade data |
| **psycopg2** | PostgreSQL adapter for Python |
| **python-dotenv** | Loads database credentials from a `.env` file |
| **tabulate** | Formats query results as readable CLI tables |

---

## ⚙️ Setup & Installation

### 1. Install dependencies

```bash
pip install psycopg2-binary python-dotenv tabulate
```

### 2. Create the database table

Run the schema in your PostgreSQL instance:

```bash
psql -U <your_user> -d <your_db> -f schema.sql
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
DB_NAME=your_database_name
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### 4. Run the app

```bash
python main.py
```

---

## 🗃️ Database Schema

```sql
CREATE TABLE trades (
    id          SERIAL PRIMARY KEY,
    symbol      VARCHAR(20)    NOT NULL,
    direction   VARCHAR(10)    NOT NULL,   -- 'LONG' or 'SHORT'
    entry_price NUMERIC(12,2)  NOT NULL,
    exit_price  NUMERIC(12,2)  NOT NULL,
    quantity    NUMERIC(12,4)  NOT NULL,
    trade_date  DATE           NOT NULL,
    pnl         NUMERIC(12,2),
    result      VARCHAR(10)                -- 'WIN', 'LOSS', or 'BREAKEVEN'
);
```

---

## 📐 Formulas

### PnL (Profit & Loss)

The PnL is calculated at trade entry based on direction:

**LONG trade:**
```
PnL = (Exit Price − Entry Price) × Quantity
```

**SHORT trade:**
```
PnL = (Entry Price − Exit Price) × Quantity
```

---

### Result Classification

```
PnL > 0  →  WIN
PnL < 0  →  LOSS
PnL = 0  →  BREAKEVEN
```

---

### Win Rate

```
Win Rate (%) = (Number of Winning Trades / Total Trades) × 100
```

---

### Average Win

```
Average Win = Mean of PnL values where PnL > 0
```

---

### Average Loss

```
Average Loss = Mean of PnL values where PnL < 0
```

---

### Profit Factor

```
Profit Factor = Gross Profit / |Gross Loss|

where:
  Gross Profit = SUM of all positive PnL values
  Gross Loss   = SUM of absolute values of all negative PnL values
```

> A Profit Factor > 1.0 means the strategy is profitable overall.

---

## 📋 CLI Menu Options

| Option | Action |
|---|---|
| 1 | Add a new trade |
| 2 | View all trades |
| 3 | Filter trades by symbol |
| 4 | Filter trades by date range |
| 5 | Update an existing trade |
| 6 | Delete a trade |
| 7 | Calculate Total PnL |
| 8 | Calculate Win Rate |
| 9 | Calculate Average Win |
| 10 | Calculate Average Loss |
| 11 | Calculate Profit Factor |
| 12 | Exit |

---

## 🐛 Known Bugs

- **`filter_by_symbol`** in `crud.py` queries `tables` (typo) instead of `trades`, and uses date parameters instead of a symbol filter. The function signature in `main.py` also passes only one argument (`symbol`) while the function definition expects two.

---

## 🎤 Questions an Interviewer Might Ask

**Q1. Why did you use PostgreSQL instead of a simpler option like SQLite?**

PostgreSQL is production-grade and better suited for financial data. It supports `NUMERIC(12,2)` for precise decimal arithmetic — critical when dealing with money, where floating-point rounding errors from `FLOAT` types can cause incorrect PnL calculations. It also scales well if the project were extended to multiple users or connected to a web frontend.

---

**Q2. Why are database credentials stored in a `.env` file instead of directly in the code?**

Hardcoding credentials is a security risk — anyone with access to the source code (e.g. via a public GitHub repo) would have access to the database. Using `python-dotenv` to load them from a `.env` file keeps secrets out of version control. The `.env` file should always be listed in `.gitignore`.

---

**Q3. How does the app calculate PnL differently for LONG and SHORT trades?**

For a LONG trade you profit when price goes up, so PnL = `(Exit − Entry) × Quantity`. For a SHORT trade you profit when price goes down, so the formula is reversed: PnL = `(Entry − Exit) × Quantity`. This is handled in `main.py` before inserting or updating a record, so the database always stores the final computed value.

---

**Q4. What does Profit Factor tell you, and what is a "good" value?**

Profit Factor is the ratio of total gross profit to total gross loss. A value of 1.0 means you break even overall. Anything above 1.0 means the strategy makes money — for example, a Profit Factor of 2.0 means you earn ₹2 for every ₹1 lost. Most professional traders target a Profit Factor above 1.5 to 2.0 to account for costs like brokerage and slippage.

---

**Q5. How would you improve this project if you had more time?**

Several improvements come to mind: (1) wrap the raw `psycopg2` calls in a context manager or ORM like SQLAlchemy to prevent connection leaks if an exception occurs mid-function; (2) add input validation so invalid dates or negative quantities are rejected before hitting the database; (3) fix the `filter_by_symbol` bug and add proper unit tests; (4) export trade history to CSV for external analysis; and (5) add a `max_drawdown` metric to better measure risk.

---

## 📌 Notes

- Credentials are never hardcoded; always use the `.env` file.
- The `.env` file should be added to `.gitignore` to avoid leaking secrets.
