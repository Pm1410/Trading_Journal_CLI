from db import connect_db
from tabulate import tabulate

def add_trade(symbol,directon,entry_price,exit_price,quantity,trade_date,pnl,result):
    conn = connect_db()

    cursor=conn.cursor()
    query='''
    INSERT INTO trades
    (Symbol,Direction,Entry_Price,Exit_Price,Quantity,Trade_Date,PnL,Result)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)'''

    values=(
        symbol,directon,entry_price,exit_price,quantity,trade_date,pnl,result
    )

    cursor.execute(query,values)

    conn.commit()

    print("Added To Table Successfully..")

    cursor.close()

    conn.close()

def view_trades():
    conn = connect_db()

    cursor=conn.cursor()

    query='''
        SELECT * from trades
        '''
    cursor.execute(query)

    rows = cursor.fetchall()

    headers = [
        "ID",
        "Symbol",
        "Direction",
        "Entry",
        "Exit",
        "Qty",
        "Date",
        "PnL",
        "Result"
    ]

    print(tabulate(rows, headers=headers, tablefmt="grid"))

    cursor.close()
    conn.close()
    

from tabulate import tabulate
from db import connect_db

def filter_by_date_range(start_date, end_date):

    conn = connect_db()
    cursor = conn.cursor()

    query = """
    SELECT * FROM trades
    WHERE trade_date BETWEEN %s AND %s
    """

    cursor.execute(query, (start_date, end_date))

    rows = cursor.fetchall()

    headers = [
        "ID",
        "Symbol",
        "Direction",
        "Entry",
        "Exit",
        "Quantity",
        "Date",
        "PnL",
        "Result"
    ]

    print(tabulate(rows, headers=headers, tablefmt="grid"))

    cursor.close()
    conn.close()


def filter_by_symbol(initial,final):
    conn=connect_db()

    cursor=conn.cursor()

    query='''
        select * from tables where trade_date between %s and %s            
'''
    values=initial,final

    cursor.execute(query,values)

    rows = cursor.fetchall()

    headers = [
        "ID",
        "Symbol",
        "Direction",
        "Entry",
        "Exit",
        "Qty",
        "Date",
        "PnL",
        "Result"
    ]

    print(tabulate(rows,headers,"grid"))

    cursor.close()
    conn.close()

from db import connect_db

def update_trade(trade_id, exit_price, pnl, result):

    conn = connect_db()
    cursor = conn.cursor()

    query = """
    UPDATE trades
    SET exit_price = %s,
        pnl = %s,
        result = %s
    WHERE id = %s
    """

    values = (
        exit_price,
        pnl,
        result,
        trade_id
    )

    cursor.execute(query, values)

    conn.commit()

    print("Trade updated successfully")

    cursor.close()
    conn.close()

from db import connect_db



def delete_trade(trade_id):

    conn = connect_db()
    cursor = conn.cursor()

    query = """
    DELETE FROM trades
    WHERE id = %s
    """

    cursor.execute(query, (trade_id,))

    conn.commit()

    print("Trade deleted successfully")

    cursor.close()
    conn.close()

from db import connect_db

