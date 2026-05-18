import heapq

def minimize_cables_cost(cable_lengths):
    """
    Знаходить мінімальні загальні витрати на об'єднання кабелів.
    """
    if not cable_lengths:
        return 0
        
    # Перетворюємо список довжин кабелів на мін-купу (змінює список на місці за O(n))
    heapq.heapify(cable_lengths)
    
    total_cost = 0
    
    # Працюємо, поки в купі є більше одного кабелю для з'єднання
    while len(cable_lengths) > 1:
        # Витягуємо два найкоротші кабелі
        first = heapq.heappop(cable_lengths)
        second = heapq.heappop(cable_lengths)
        
        # Об'єднуємо їх (витрати дорівнюють сумі їхніх довжин)
        cost = first + second
        total_cost += cost
        
        # Додаємо новий утворений кабель назад у купу для подальшого об'єднання
        heapq.heappush(cable_lengths, cost)
        
    return total_cost

# Тестування Завдання 3
cables = [15, 4, 8, 2]
print("Мінімальні загальні витрати на об'єднання:", minimize_cables_cost(cables)) 
# Покрокове пояснення для списку [15, 4, 8, 2]:
# 1. З'єднуємо 2 і 4 -> витрати 6. Залишилися кабелі: [6, 8, 15]
# 2. З'єднуємо 6 і 8 -> витрати 14. Залишилися кабелі: [14, 15]
# 3. З'єднуємо 14 і 15 -> витрати 29. 
# Загальні витрати: 6 + 14 + 29 = 49