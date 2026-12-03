import json
import sys

#////////CHANGES MADE-[Code n+6]//////////
# Added type hinting, moved file reading into a reader() function, added a check
# that the JSON is a list of ticket objects, removed unused imports, and reworded
# the empty-file message

def counter(tickets: list[dict[str, str]], key: str, value: str) -> int:
    count = 0
    for ticket in tickets:
        if ticket.get(key, 'missing') == value:
            count += 1
    return count

def customer_with_most_open_ticket(tickets: list[dict[str, str]]) -> tuple[str, int]:
    most_open_ticket = {}
    highest_count = 0
    winner = []
    for ticket in tickets:
        customer = ticket.get('customer', 'missing')
        status = ticket.get('status', 'missing')
        if status == 'open':
            most_open_ticket[customer] = most_open_ticket.get(customer, 0) + 1

    for customer, count in most_open_ticket.items():
        if count > highest_count:
            highest_count = count
            winner = [customer]

        elif count == highest_count:
            winner.append(customer)
    if not winner:
        return "None", 0

    winner = ', '.join(winner)
    return winner, highest_count

def reader(file_path: str) -> list[dict[str, str]]:
    try:
        with open(file_path, 'r') as f:
            tickets = json.load(f)
    except json.JSONDecodeError:
        print('Error: The file exists but does not contain valid JSON format.')
        sys.exit(1)
    except (IsADirectoryError, PermissionError):
        print('Error: Cannot read this path. It may be a directory, or you may not have permission to open it.')
        sys.exit(1)
    except FileNotFoundError:
        print('Error: File does not exist\nCheck if the file name/extension/path is correct')
        sys.exit(1)

    if not isinstance(tickets, list) or not all(isinstance(t, dict) for t in tickets):
        print('Error: Expected a JSON list of ticket objects.')
        sys.exit(1)
    if not tickets:
        print('No tickets found in the file')
        sys.exit(1)
    return tickets

def main() -> None:
    file_path = sys.argv[1]
    tickets = reader(file_path)
    open_ticket = counter(tickets, 'status', 'open')
    closed_tickets = counter(tickets, 'status', 'closed')
    high_priority_tickets = counter(tickets, 'priority', 'high')
    customer, count = customer_with_most_open_ticket(tickets)

    print('=========SUPPORT DASHBOARD===========\n')
    print(f'Open Tickets: {open_ticket}\n')
    print(f'Closed Tickets: {closed_tickets}\n')
    print(f'High Priority Tickets: {high_priority_tickets}\n')
    print(f'Customer with Most Ticket: \n{customer} ({count})')
    print('=====================================')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('ERROR: Missing inputs')
        print('Usage: python mini_dashboard.py <path_to_json_file>')
        sys.exit(1)
    main()
