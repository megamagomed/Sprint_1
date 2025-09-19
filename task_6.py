types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
} 

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
} 

def delete_dublicates(tickets):
    all_tickets = tickets[1].copy()
    for i in range(2,6):
        for ticket in tickets[i].copy():
            if ticket in all_tickets:
                tickets[i].remove(ticket)
            else:
                all_tickets.append(ticket)
    return tickets


def types_tickets(types, tickets_without_dublicates):
    tickets_by_types = {}
    for i in range(1,6):
        tickets_by_types[types[i]] =  tickets_without_dublicates[i]
    return tickets_by_types

tickets_without_dublicates = delete_dublicates(tickets)
print(types_tickets(types, tickets_without_dublicates))