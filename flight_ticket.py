def calculate_total_ticket_cost(no_of_adults, no_of_children):
    total_ticket_cost=0
    t1=(no_of_adults*37550.0)+(no_of_children*(1/3)*37550.0) 
    t2=t1+(7/100)*t1
    total_ticket_cost=t2-(t2/10)
    return total_ticket_cost

total_ticket_cost=calculate_total_ticket_cost(5,2)
print("Total Ticket Cost:",total_ticket_cost)