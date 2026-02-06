"""
OBSERVER PATTERN - Real-World Stock Market Example

Scenario: A stock exchange publishes price updates for stocks.
Multiple observers (dashboard, alert system, trading bot) react
to price changes in their own way.
"""

from abc import ABC, abstractmethod


# Subject - Stock Exchange
class Stock:
    """A stock that notifies observers when its price changes"""
    def __init__(self, symbol, price):
        self.symbol = symbol
        self._price = price
        self._observers = []
        self._price_history = [price]

    def attach(self, observer):
        self._observers.append(observer)

    def detach(self, observer):
        self._observers.remove(observer)

    def notify(self):
        for observer in self._observers:
            observer.update(self)

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, new_price):
        old_price = self._price
        self._price = new_price
        self._price_history.append(new_price)
        self.change = new_price - old_price
        self.change_percent = (self.change / old_price) * 100
        self.notify()

    @property
    def price_history(self):
        return self._price_history


# Abstract Observer
class StockObserver(ABC):
    """Base class for stock observers"""
    @abstractmethod
    def update(self, stock):
        pass


# Concrete Observer 1 - Price Display Dashboard
class DashboardDisplay(StockObserver):
    """Displays current stock prices on a dashboard"""
    def __init__(self, name):
        self.name = name

    def update(self, stock):
        arrow = "▲" if stock.change > 0 else "▼" if stock.change < 0 else "─"
        color_indicator = "+" if stock.change > 0 else ""
        print(f"  [DASHBOARD {self.name}] {stock.symbol}: "
              f"${stock.price:.2f} {arrow} "
              f"({color_indicator}{stock.change_percent:.1f}%)")


# Concrete Observer 2 - Price Alert System
class PriceAlert(StockObserver):
    """Sends alerts when price crosses a threshold"""
    def __init__(self, stock_symbol, lower_bound, upper_bound):
        self.stock_symbol = stock_symbol
        self.lower_bound = lower_bound
        self.upper_bound = upper_bound

    def update(self, stock):
        if stock.symbol != self.stock_symbol:
            return

        if stock.price <= self.lower_bound:
            print(f"  🔔 [ALERT] {stock.symbol} dropped to ${stock.price:.2f}! "
                  f"Below ${self.lower_bound:.2f} threshold - BUY signal!")
        elif stock.price >= self.upper_bound:
            print(f"  🔔 [ALERT] {stock.symbol} rose to ${stock.price:.2f}! "
                  f"Above ${self.upper_bound:.2f} threshold - SELL signal!")


# Concrete Observer 3 - Simple Trading Bot
class TradingBot(StockObserver):
    """Automated trading based on price movements"""
    def __init__(self, name):
        self.name = name
        self.portfolio = {}

    def update(self, stock):
        # Simple strategy: buy on dips, sell on spikes
        if stock.change_percent <= -3:
            shares = self.portfolio.get(stock.symbol, 0)
            self.portfolio[stock.symbol] = shares + 10
            print(f"  🤖 [{self.name}] BUYING 10 shares of {stock.symbol} "
                  f"at ${stock.price:.2f} (dip detected)")
        elif stock.change_percent >= 5:
            shares = self.portfolio.get(stock.symbol, 0)
            if shares > 0:
                self.portfolio[stock.symbol] = max(0, shares - 10)
                print(f"  🤖 [{self.name}] SELLING 10 shares of {stock.symbol} "
                      f"at ${stock.price:.2f} (spike detected)")


# Concrete Observer 4 - Logging
class TradeLogger(StockObserver):
    """Logs all price changes for audit"""
    def __init__(self):
        self.log = []

    def update(self, stock):
        entry = f"{stock.symbol}: ${stock.price:.2f} ({stock.change:+.2f})"
        self.log.append(entry)


if __name__ == "__main__":
    print("=== Observer Pattern - Stock Market Example ===\n")

    # Create stocks (Subjects)
    apple = Stock("AAPL", 150.00)
    google = Stock("GOOGL", 2800.00)

    # Create observers
    dashboard = DashboardDisplay("Main")
    apple_alert = PriceAlert("AAPL", lower_bound=140.00, upper_bound=160.00)
    bot = TradingBot("AlphaBot")
    logger = TradeLogger()

    # Subscribe observers to stocks
    apple.attach(dashboard)
    apple.attach(apple_alert)
    apple.attach(bot)
    apple.attach(logger)

    google.attach(dashboard)
    google.attach(bot)
    google.attach(logger)

    # Simulate market activity
    print("--- Market Opens ---")

    print("\nAAPL price updates:")
    apple.price = 152.50
    apple.price = 155.00
    apple.price = 161.00  # Triggers alert
    apple.price = 145.00  # Triggers alert + bot buy
    apple.price = 139.50  # Triggers alert

    print("\n" + "=" * 60)

    print("\nGOOGL price updates:")
    google.price = 2750.00
    google.price = 2950.00  # Triggers bot sell

    print("\n" + "=" * 60)

    # Show trade log
    print("\nTrade Log (all recorded price changes):")
    for entry in logger.log:
        print(f"  {entry}")

    print(f"\nBot portfolio: {bot.portfolio}")

    print("\n" + "=" * 60)
    print("\nKey Point: Multiple observers (dashboard, alerts, bots, logger)")
    print("all react independently to the same stock price changes.")
    print("Adding a new observer requires zero changes to the Stock class!")
