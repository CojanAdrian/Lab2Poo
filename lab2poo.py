# ticket_system_private.py

class Ticket:
    def __init__(self, ticket_id, event_name, price, seat_number):
        self.__ticket_id = ticket_id
        self.__event_name = event_name
        self.__price = price
        self.__seat_number = seat_number
        self.__is_used = False

    # --- Getters (to read private values safely) ---
    def get_ticket_id(self):
        return self.__ticket_id

    def get_event_name(self):
        return self.__event_name

    def get_price(self):
        return self.__price

    def get_seat_number(self):
        return self.__seat_number

    def is_used(self):
        return self.__is_used

    # --- Methods ---
    def validate(self):
        if not self.__is_used:
            print(f"Ticket {self.__ticket_id} is valid for {self.__event_name}.")
        else:
            print(f"Ticket {self.__ticket_id} has already been used.")

    def mark_as_used(self):
        self.__is_used = True
        print(f"Ticket {self.__ticket_id} marked as used.")

    def apply_discount(self, percent):
        discount = self.__price * (percent / 100)
        self.__price -= discount
        print(f"Discount applied: {percent}%. New price: {self.__price}")

    def print_details(self):
        print(f"[Ticket] ID: {self.__ticket_id}, Event: {self.__event_name}, "
              f"Seat: {self.__seat_number}, Price: {self.__price}, Used: {self.__is_used}")


class Event:
    def __init__(self, name, date, location):
        self.__name = name
        self.__date = date
        self.__location = location

    # Getters
    def get_name(self):
        return self.__name

    def get_date(self):
        return self.__date

    def get_location(self):
        return self.__location

    def get_details(self):
        print(f"[Event] {self.__name} on {self.__date} at {self.__location}")


class Customer:
    def __init__(self, name, email):
        self.__name = name
        self.__email = email
        self.__tickets = []

    # Getters
    def get_name(self):
        return self.__name

    def get_email(self):
        return self.__email

    def get_tickets(self):
        return self.__tickets

    def buy_ticket(self, event, price, seat_number):
        ticket_id = len(self.__tickets) + 1
        new_ticket = Ticket(ticket_id, event.get_name(), price, seat_number)
        self.__tickets.append(new_ticket)
        print(f"{self.__name} bought a ticket for {event.get_name()} - Seat {seat_number}")
        return new_ticket


class Payment:
    def __init__(self, amount, method):
        self.__amount = amount
        self.__method = method
        self.__is_confirmed = False

    # Getters
    def get_amount(self):
        return self.__amount

    def get_method(self):
        return self.__method

    def is_confirmed(self):
        return self.__is_confirmed

    def process_payment(self):
        self.__is_confirmed = True
        print(f"[Payment] {self.__amount} paid via {self.__method}. Payment confirmed.")


# --- Example Usage ---
if __name__ == "__main__":
    # Create event
    event = Event("Rock Concert", "2025-11-20", "National Arena")

    # Create customer
    customer = Customer("Alex", "alex@mail.com")

    # Customer buys ticket
    ticket = customer.buy_ticket(event, price=120, seat_number="B12")

    # Make payment
    payment = Payment(120, "Credit Card")
    payment.process_payment()

    # Use the ticket
    ticket.validate()
    ticket.mark_as_used()
    ticket.print_details()
