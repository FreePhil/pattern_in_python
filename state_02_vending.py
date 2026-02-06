"""
STATE PATTERN - Vending Machine Example

This is the classic State Pattern example. A vending machine has multiple
states, and the same action (insert coin, select item, dispense) behaves
differently depending on the current state.

States:
- Idle: Waiting for money
- HasMoney: Money inserted, waiting for selection
- Dispensing: Dispensing item
- OutOfStock: No items available
"""

# ============================================================
# STATE INTERFACE
# ============================================================

class VendingMachineState:
    """Base state for vending machine"""
    def insert_money(self, machine, amount):
        raise NotImplementedError()

    def select_item(self, machine, item):
        raise NotImplementedError()

    def dispense(self, machine):
        raise NotImplementedError()

    def cancel(self, machine):
        raise NotImplementedError()


# ============================================================
# CONCRETE STATES
# ============================================================

class IdleState(VendingMachineState):
    """Waiting for customer to insert money"""
    def insert_money(self, machine, amount):
        print(f"💰 Inserted ${amount:.2f}")
        machine.add_money(amount)
        print(f"   Total: ${machine.current_money:.2f}")
        machine.set_state(HasMoneyState())

    def select_item(self, machine, item):
        print("❌ Please insert money first!")

    def dispense(self, machine):
        print("❌ Cannot dispense. No money inserted!")

    def cancel(self, machine):
        print("ℹ️  Nothing to cancel.")


class HasMoneyState(VendingMachineState):
    """Money inserted, waiting for item selection"""
    def insert_money(self, machine, amount):
        print(f"💰 Inserted ${amount:.2f}")
        machine.add_money(amount)
        print(f"   Total: ${machine.current_money:.2f}")

    def select_item(self, machine, item):
        if item not in machine.inventory:
            print(f"❌ Item '{item}' not available!")
            return

        if machine.inventory[item]['quantity'] <= 0:
            print(f"❌ Item '{item}' out of stock!")
            return

        price = machine.inventory[item]['price']

        if machine.current_money < price:
            needed = price - machine.current_money
            print(f"❌ Insufficient funds! Need ${needed:.2f} more.")
            return

        print(f"✓ Selected: {item} (${price:.2f})")
        machine.selected_item = item
        machine.set_state(DispensingState())
        machine.dispense()

    def dispense(self, machine):
        print("❌ Please select an item first!")

    def cancel(self, machine):
        print(f"💵 Refunding ${machine.current_money:.2f}")
        machine.current_money = 0
        machine.set_state(IdleState())


class DispensingState(VendingMachineState):
    """Dispensing the selected item"""
    def insert_money(self, machine, amount):
        print("⏳ Please wait, dispensing in progress...")

    def select_item(self, machine, item):
        print("⏳ Please wait, dispensing in progress...")

    def dispense(self, machine):
        item = machine.selected_item
        price = machine.inventory[item]['price']

        print(f"📦 Dispensing {item}...")

        # Update inventory
        machine.inventory[item]['quantity'] -= 1

        # Calculate change
        change = machine.current_money - price
        if change > 0:
            print(f"💵 Returning change: ${change:.2f}")

        machine.current_money = 0
        machine.selected_item = None

        # Check if out of stock
        if all(item['quantity'] == 0 for item in machine.inventory.values()):
            print("⚠️  Machine is now out of stock!")
            machine.set_state(OutOfStockState())
        else:
            machine.set_state(IdleState())

    def cancel(self, machine):
        print("❌ Cannot cancel during dispensing!")


class OutOfStockState(VendingMachineState):
    """All items are out of stock"""
    def insert_money(self, machine, amount):
        print("❌ Machine is out of stock! Cannot accept money.")

    def select_item(self, machine, item):
        print("❌ Machine is out of stock!")

    def dispense(self, machine):
        print("❌ Machine is out of stock!")

    def cancel(self, machine):
        print("ℹ️  Nothing to cancel.")


# ============================================================
# CONTEXT
# ============================================================

class VendingMachine:
    """The vending machine (Context)"""
    def __init__(self):
        self._state = IdleState()
        self.current_money = 0
        self.selected_item = None
        self.inventory = {
            'Coke': {'price': 1.50, 'quantity': 3},
            'Chips': {'price': 1.00, 'quantity': 2},
            'Candy': {'price': 0.75, 'quantity': 1},
            'Water': {'price': 1.25, 'quantity': 0},  # Out of stock
        }

    def set_state(self, state):
        """Change state"""
        self._state = state

    def add_money(self, amount):
        """Add money to current balance"""
        self.current_money += amount

    def insert_money(self, amount):
        """Delegate to current state"""
        self._state.insert_money(self, amount)

    def select_item(self, item):
        """Delegate to current state"""
        self._state.select_item(self, item)

    def dispense(self):
        """Delegate to current state"""
        self._state.dispense(self)

    def cancel(self):
        """Delegate to current state"""
        self._state.cancel(self)

    def show_inventory(self):
        """Display available items"""
        print("\n📋 INVENTORY:")
        print("-" * 40)
        for item, info in self.inventory.items():
            status = "✓" if info['quantity'] > 0 else "✗"
            print(f"{status} {item:10s} ${info['price']:.2f} ({info['quantity']} left)")
        print("-" * 40)


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*60)
    print("      State Pattern - Vending Machine Example")
    print("="*60)

    machine = VendingMachine()
    machine.show_inventory()

    # Scenario 1: Successful purchase
    print("\n" + "="*60)
    print("SCENARIO 1: Successful Purchase")
    print("="*60)
    machine.select_item('Coke')  # No money yet
    machine.insert_money(1.00)
    machine.insert_money(0.75)   # Total: $1.75
    machine.select_item('Coke')  # Price: $1.50, change: $0.25

    # Scenario 2: Cancel transaction
    print("\n" + "="*60)
    print("SCENARIO 2: Cancel Transaction")
    print("="*60)
    machine.insert_money(2.00)
    machine.cancel()  # Get refund

    # Scenario 3: Insufficient funds
    print("\n" + "="*60)
    print("SCENARIO 3: Insufficient Funds")
    print("="*60)
    machine.insert_money(1.00)
    machine.select_item('Coke')  # Price: $1.50, need $0.50 more

    # Add more money
    machine.insert_money(0.50)
    machine.select_item('Coke')

    # Scenario 4: Out of stock item
    print("\n" + "="*60)
    print("SCENARIO 4: Out of Stock Item")
    print("="*60)
    machine.insert_money(1.50)
    machine.select_item('Water')  # Out of stock

    # Try another item
    machine.select_item('Chips')

    # Scenario 5: Buy last item -> Machine goes out of stock
    print("\n" + "="*60)
    print("SCENARIO 5: Buy Last Items")
    print("="*60)
    machine.insert_money(1.00)
    machine.select_item('Chips')  # Last chips

    machine.insert_money(1.00)
    machine.select_item('Candy')  # Last candy -> Machine out of stock

    # Try to buy when out of stock
    print("\n" + "="*60)
    print("SCENARIO 6: Machine Out of Stock")
    print("="*60)
    machine.insert_money(1.00)  # Can't insert money
    machine.select_item('Coke')  # Can't select

    # Final inventory
    machine.show_inventory()

    print("\n\n" + "="*60)
    print("🔑 KEY LEARNING POINTS:")
    print("="*60)
    print("""
1. STATE-DEPENDENT BEHAVIOR:
   - Same action (insert_money, select_item) behaves differently
   - Behavior depends on current state (Idle, HasMoney, etc.)

2. STATE TRANSITIONS:
   - Idle → HasMoney (when money inserted)
   - HasMoney → Dispensing (when item selected)
   - Dispensing → Idle (after dispensing)
   - Any → OutOfStock (when all items gone)

3. BENEFITS:
   ✓ Each state handles its own logic
   ✓ Easy to add new states
   ✓ No complex if/else chains
   ✓ State transitions are explicit

4. WITHOUT STATE PATTERN:
   You'd have code like:
   if state == IDLE:
       if action == INSERT_MONEY:
           ...
   elif state == HAS_MONEY:
       if action == INSERT_MONEY:
           ...
       elif action == SELECT_ITEM:
           ...
   # Gets messy quickly! 😵

5. WITH STATE PATTERN:
   ✓ Each state is a class
   ✓ Clean, organized, maintainable
""")
