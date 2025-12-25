import pulp

# --- Constants: Resource Constraints ---
WATER_AVAILABLE = 100
SUGAR_AVAILABLE = 50
LEMON_JUICE_AVAILABLE = 30
FRUIT_PUREE_AVAILABLE = 40

# --- Constants: Resource Requirements per Unit ---
# Lemonade requirements: 2 Water, 1 Sugar, 1 Lemon Juice
WATER_PER_LEMONADE = 2
SUGAR_PER_LEMONADE = 1
LEMON_JUICE_PER_LEMONADE = 1

# Fruit Juice requirements: 1 Water, 2 Fruit Puree
WATER_PER_JUICE = 1
FRUIT_PUREE_PER_JUICE = 2


def production_optimization():
    # 1. Initialize the Optimization Problem
    # pulp.LpMaximize defines this as a maximization problem
    model = pulp.LpProblem("Beverage_Production_Optimization", pulp.LpMaximize)

    # 2. Define Decision Variables
    # cat='Integer' is used because we usually produce whole units
    lemonade = pulp.LpVariable('Lemonade_Units', lowBound=0, cat='Integer')
    fruit_juice = pulp.LpVariable('Fruit_Juice_Units', lowBound=0, cat='Integer')

    # 3. Define Objective Function
    # Maximize the sum of both products
    model += lemonade + fruit_juice, "Total_Output"

    # 4. Define Constraints
    model += (WATER_PER_LEMONADE * lemonade + WATER_PER_JUICE * fruit_juice <= WATER_AVAILABLE, 
              "Water_Limit")
    
    model += (SUGAR_PER_LEMONADE * lemonade <= SUGAR_AVAILABLE, 
              "Sugar_Limit")
    
    model += (LEMON_JUICE_PER_LEMONADE * lemonade <= LEMON_JUICE_AVAILABLE, 
              "Lemon_Juice_Limit")
    
    model += (FRUIT_PUREE_PER_JUICE * fruit_juice <= FRUIT_PUREE_AVAILABLE, 
              "Fruit_Puree_Limit")

    # 5. Solve the Problem
    # msg=False hides the technical solver logs for a cleaner output
    status = model.solve(pulp.PULP_CBC_CMD(msg=False))

    # 6. Gather Results
    return {
        'status': pulp.LpStatus[status],
        'lemonade': lemonade.varValue,
        'fruit_juice': fruit_juice.varValue,
        'total': pulp.value(model.objective)
    }


def print_results(result):
    """Prints a formatted report of the optimization results."""
    print("=" * 40)
    print(f"{'PRODUCTION OPTIMIZATION REPORT':^40}")
    print("=" * 40)
    print(f"Solver Status: {result['status']}")
    
    if result['status'] == 'Optimal':
        print(f"\nOptimal Production Plan:")
        print(f" - Lemonade:    {result['lemonade']:>5.0f} units")
        print(f" - Fruit Juice: {result['fruit_juice']:>5.0f} units")
        print("-" * 40)
        print(f"Total Products: {result['total']:>5.0f} units")
        
        # Calculate Resource Usage
        water_used = (result['lemonade'] * WATER_PER_LEMONADE) + (result['fruit_juice'] * WATER_PER_JUICE)
        sugar_used = result['lemonade'] * SUGAR_PER_LEMONADE
        lemon_used = result['lemonade'] * LEMON_JUICE_PER_LEMONADE
        puree_used = result['fruit_juice'] * FRUIT_PUREE_PER_JUICE
        
        print(f"\nResource Usage:")
        print(f" - Water:       {water_used:>5.0f} / {WATER_AVAILABLE}")
        print(f" - Sugar:       {sugar_used:>5.0f} / {SUGAR_AVAILABLE}")
        print(f" - Lemon Juice: {lemon_used:>5.0f} / {LEMON_JUICE_AVAILABLE}")
        print(f" - Fruit Puree: {puree_used:>5.0f} / {FRUIT_PUREE_AVAILABLE}")
    else:
        print("\n[!] Error: The solver could not find an optimal solution.")
    
    print("=" * 40)


def main():
    try:
        results = production_optimization()
        print_results(results)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()