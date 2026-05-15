from crud import (
    add_trade,
    view_trades,
    filter_by_symbol,
    filter_by_date_range,
    update_trade,
    delete_trade
)

from analytics import (
    calculate_total_pnl,
    calculate_win_rate,
    average_win,
    average_loss,
    profit_factor
)


while True:

    print("\n========== Trading Journal CLI ==========")

    print("1. Add Trade")
    print("2. View All Trades")
    print("3. Filter By Symbol")
    print("4. Filter By Date Range")
    print("5. Update Trade")
    print("6. Delete Trade")
    print("7. Total PnL")
    print("8. Win Rate")
    print("9. Average Win")
    print("10. Average Loss")
    print("11. Profit Factor")
    print("12. Exit")

    choice = input("\nEnter your choice: ")

    # ==========================================
    # ADD TRADE
    # ==========================================

    if choice == "1":

        symbol = input("Enter Symbol: ").upper()

        direction = input("Enter Direction (LONG/SHORT): ").upper()

        entry_price = float(input("Enter Entry Price: "))

        exit_price = float(input("Enter Exit Price: "))

        quantity = float(input("Enter Quantity: "))

        trade_date = input("Enter Trade Date (YYYY-MM-DD): ")

        # ------------------------------------------
        # Calculate PnL
        # ------------------------------------------

        if direction == "LONG":

            pnl = (exit_price - entry_price) * quantity

        elif direction == "SHORT":

            pnl = (entry_price - exit_price) * quantity

        else:

            print("Invalid direction")
            continue

        # ------------------------------------------
        # WIN OR LOSS
        # ------------------------------------------

        if pnl > 0:
            result = "WIN"

        elif pnl < 0:
            result = "LOSS"

        else:
            result = "BREAKEVEN"

        # ------------------------------------------
        # INSERT INTO DATABASE
        # ------------------------------------------

        add_trade(
            symbol,
            direction,
            entry_price,
            exit_price,
            quantity,
            trade_date,
            pnl,
            result
        )

    # ==========================================
    # VIEW ALL TRADES
    # ==========================================

    elif choice == "2":

        view_trades()

    # ==========================================
    # FILTER BY SYMBOL
    # ==========================================

    elif choice == "3":

        symbol = input("Enter Symbol: ").upper()

        filter_by_symbol(symbol)

    # ==========================================
    # FILTER BY DATE RANGE
    # ==========================================

    elif choice == "4":

        start_date = input("Enter Start Date (YYYY-MM-DD): ")

        end_date = input("Enter End Date (YYYY-MM-DD): ")

        filter_by_date_range(start_date, end_date)

    # ==========================================
    # UPDATE TRADE
    # ==========================================

    elif choice == "5":

        trade_id = int(input("Enter Trade ID: "))

        direction = input("Enter Direction (LONG/SHORT): ").upper()

        entry_price = float(input("Enter Entry Price: "))

        new_exit_price = float(input("Enter New Exit Price: "))

        quantity = float(input("Enter Quantity: "))

        # ------------------------------------------
        # RECALCULATE PNL
        # ------------------------------------------

        if direction == "LONG":

            pnl = (new_exit_price - entry_price) * quantity

        elif direction == "SHORT":

            pnl = (entry_price - new_exit_price) * quantity

        else:

            print("Invalid direction")
            continue

        # ------------------------------------------
        # UPDATE RESULT
        # ------------------------------------------

        if pnl > 0:
            result = "WIN"

        elif pnl < 0:
            result = "LOSS"

        else:
            result = "BREAKEVEN"

        update_trade(
            trade_id,
            new_exit_price,
            pnl,
            result
        )

    # ==========================================
    # DELETE TRADE
    # ==========================================

    elif choice == "6":

        trade_id = int(input("Enter Trade ID to Delete: "))

        confirmation = input(
            "Are you sure? (yes/no): "
        ).lower()

        if confirmation == "yes":

            delete_trade(trade_id)

        else:

            print("Deletion cancelled")

    # ==========================================
    # TOTAL PNL
    # ==========================================

    elif choice == "7":

        calculate_total_pnl()

    # ==========================================
    # WIN RATE
    # ==========================================

    elif choice == "8":

        calculate_win_rate()

    # ==========================================
    # AVERAGE WIN
    # ==========================================

    elif choice == "9":

        average_win()

    # ==========================================
    # AVERAGE LOSS
    # ==========================================

    elif choice == "10":

        average_loss()

    # ==========================================
    # PROFIT FACTOR
    # ==========================================

    elif choice == "11":

        profit_factor()

    # ==========================================
    # EXIT
    # ==========================================

    elif choice == "12":

        print("Exiting Trading Journal CLI")

        break

    # ==========================================
    # INVALID CHOICE
    # ==========================================

    else:

        print("Invalid choice. Please try again.")