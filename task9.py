# Write a program that calculates the total stock in a company from the array/list below if we know that the stock is the last digit in every array/list.

# prods = [[‘omo’,’30kshs’,’300’], [‘milk’,’50kshs’,’200’],[‘bread’,’45kshs’,’359’], [‘coffee’,’5kshs’,’79’]]

prods = [['omo', '30ksh', '300'], ['milk', '50ksh', '200'], ['bread', '45ksh', '359'], ['coffee', '5kshs', '79']]
print(prods[0][2])

def stocks_total(prod):
    stock = 0
    for prod in prods:
        print(prod)
        stock += int(prod[2])

    return stock

print(stocks_total(prods))

# Alt method
def stocks_total(prod):
    stock = 0
    for _, _, prod in prods:
        print(prod)
        stock += int(prod)

    return stock

print(stocks_total(prods))