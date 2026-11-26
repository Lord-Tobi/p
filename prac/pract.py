

def main():
    camel_case = input("camelCase: ").strip()
    print(f"snake_case: {camel_to_snake(camel_case)}")


def camel_to_snake(camel_case):

        snake_case = ""
        for s in camel_case:
            if s.isupper():
                snake_case += "_"
                snake_case += s.lower()
            else:
                snake_case += s  

        return snake_case


main()




amt_due = 50
change_owed = 0
amt_acptd = [5,10,25]
print(f"Amount due: {amt_due}")
while True:
    in_coin = int(input("Insert coin: "))
    if in_coin not in amt_acptd:
        print(amt_due)
        continue
    else:
        if in_coin in amt_acptd:
            change_owed = amt_due - in_coin
            print(f"Change_owed: {change_owed}")
            continue
    break




