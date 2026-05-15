from db import connect_db
from tabulate import tabulate


def calculate_total_pnl():

    conn = connect_db()
    cursor = conn.cursor()

    query = """
    SELECT SUM(pnl)
    FROM trades
    """

    cursor.execute(query)

    total = cursor.fetchone()[0]

    print(f"Total PnL: {total}")

    cursor.close()
    conn.close()

from db import connect_db

def calculate_win_rate():

    conn = connect_db()
    cursor = conn.cursor()

    winning_query = """
    SELECT COUNT(*)
    FROM trades
    WHERE pnl > 0
    """

    total_query = """
    SELECT COUNT(*)
    FROM trades
    """

    cursor.execute(winning_query)
    winning = cursor.fetchone()[0]

    cursor.execute(total_query)
    total = cursor.fetchone()[0]

    if total == 0:
        print("No trades found")
    else:
        win_rate = (winning / total) * 100
        print(f"Win Rate: {win_rate:.2f}%")

    cursor.close()
    conn.close()

from db import connect_db

def average_win():

    conn = connect_db()
    cursor = conn.cursor()

    query = """
    SELECT AVG(pnl)
    FROM trades
    WHERE pnl > 0
    """

    cursor.execute(query)

    avg = cursor.fetchone()[0]

    print(f"Average Win: {avg}")

    cursor.close()
    conn.close()

from db import connect_db

def average_loss():

    conn = connect_db()
    cursor = conn.cursor()

    query = """
    SELECT AVG(pnl)
    FROM trades
    WHERE pnl < 0
    """

    cursor.execute(query)

    avg = cursor.fetchone()[0]

    print(f"Average Loss: {avg}")

    cursor.close()
    conn.close()

from db import connect_db

def profit_factor():

    conn = connect_db()
    cursor = conn.cursor()

    profit_query = """
    SELECT SUM(pnl)
    FROM trades
    WHERE pnl > 0
    """

    loss_query = """
    SELECT SUM(pnl)
    FROM trades
    WHERE pnl < 0
    """

    cursor.execute(profit_query)
    gross_profit = cursor.fetchone()[0] or 0

    cursor.execute(loss_query)
    gross_loss = abs(cursor.fetchone()[0] or 0)

    if gross_loss == 0:
        print("No losses found")
    else:
        pf = gross_profit / gross_loss
        print(f"Profit Factor: {pf:.2f}")

    cursor.close()
    conn.close()