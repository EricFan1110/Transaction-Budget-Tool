def transaction(names : list[str], spendings : list[float], credits = None) -> tuple:
    """ 
    Function to calculate the optimal transaction to evenly distribute spendings among a group of people.

    Args:
        names (list of str): A list of string representing names of the people involved.
        spendings (list of float): A list of double that represent people's spending amount, where the index corresponds to the index in names.
        credits (list of float or None): Credits represent the money that person didn't need to contribute, where negative credits represent 
            additional cost they have to cover.
        
    Returns:
        transactions (list of tuple): A list of tuples where each tuple contains (payer_name, receiver_name, amount).
    """

    if credits == None:
        credits = [0] * len(names)
    
    if len(names) != len(spendings) or len(names) != len(credits):
        raise ValueError("Length of names, spendings, and credits must be the same.")

    # Epsilon to avoid rounding issues
    epsilon : float = 0.01

    total = sum(spendings) + sum(credits)
    avg = total / len(names)
    to_receive = [spendings[i] - avg + credits[i] for i in range(len(names))]
    amount_due = []

    for name, balance in zip(names, to_receive):
        amount_due.append((name, -balance))
    
    amount_due.sort(key=lambda x: x[1])

    receiver_idx = 0
    payer_idx = len(amount_due) - 1
    transactions = []

    while receiver_idx < payer_idx:
        receiver, receiver_amount = amount_due[receiver_idx]
        payer, payer_amount = amount_due[payer_idx]

        transaction_amount = round(min(abs(receiver_amount), abs(payer_amount)), 2)
        transactions.append((payer, receiver, transaction_amount))

        amount_due[receiver_idx] = (receiver, receiver_amount + transaction_amount)
        amount_due[payer_idx] = (payer, payer_amount - transaction_amount)

        if abs(amount_due[receiver_idx][1]) <= epsilon:
            receiver_idx += 1
        if abs(amount_due[payer_idx][1]) <= epsilon:
            payer_idx -= 1
    return transactions

if __name__ == "__main__":
    names = []
    spendings = []
    credits = []

    while True:
        name = input("Enter name (or press 'Enter' key to finish): ")
        if name == '':
            break
        
        spending = input(f"Enter spending for {name}: ")
        credit = input(f"Enter credit for {name} (credit represent money " \
                            "this individual don't have to cover for. Negative credit " \
                            "represent additional money this individual has to cover ): ")
        try:
            if spending == '':
                spending = 0.0
            else:
                spending = float(spending)
            if credit == '':
                credit = 0.0
            else:
                credit = float(credit)
            
        except ValueError:
            print("Invalid input. Please enter numeric values for spending and credit.")
            continue
        
        names.append(name)
        spendings.append(spending)
        credits.append(credit)
    
    transactions = transaction(names, spendings, credits)
    for payer, receiver, amount in transactions:
        print(f"{payer} pays {receiver}: ${amount:.2f}")
    
    input("Press 'Enter' key to exit...")