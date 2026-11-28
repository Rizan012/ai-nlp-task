import json
import re

tickets_json_path = r"data/support_tickets.json"

with open(tickets_json_path,"r") as json_file:
    print(json_file)
    tickets_list = json.load(json_file)


unique_tickets = set()
unique_tickets_list = []

for ticket in tickets_list:
    if ticket["ticket_id"] not in unique_tickets:
        unique_tickets.add(ticket["ticket_id"])
        unique_tickets_list.append(ticket)

print(unique_tickets)
print(unique_tickets_list)



nonempty_ticket_list = []

for ticket in unique_tickets_list:
    query = ticket["query"]
    print(query)
    if query is not None and query.strip():
        nonempty_ticket_list.append(ticket)

print("---------------------------------------------")
print(nonempty_ticket_list)