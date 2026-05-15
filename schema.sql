CREATE TABLE trades (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(20) NOT NULL,
    direction VARCHAR(10) NOT NULL,
    entry_price NUMERIC(12,2) NOT NULL,
    exit_price NUMERIC(12,2) NOT NULL,
    quantity NUMERIC(12,4) NOT NULL,
    trade_date DATE NOT NULL,
    pnl NUMERIC(12,2),
    result VARCHAR(10)
);