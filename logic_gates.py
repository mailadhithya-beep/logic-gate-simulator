def AND(a, b):
    return a and b


def OR(a, b):
    return a or b


def NOT(a):
    return not a


def NAND(a, b):
    return not (a and b)


def NOR(a, b):
    return not (a or b)


def XOR(a, b):
    return a != b


def XNOR(a, b):
    return a == b


def to_binary(value):
    return 1 if value else 0


def print_truth_table(gate_name, gate_func, inputs=2):
    print(f"\n{gate_name} Truth Table")
    print("-" * 20)
    if inputs == 1:
        print("A | OUT")
        for a in [0, 1]:
            result = gate_func(bool(a))
            print(f"{a} | {to_binary(result)}")
    else:
        print("A B | OUT")
        for a in [0, 1]:
            for b in [0, 1]:
                result = gate_func(bool(a), bool(b))
                print(f"{a} {b} | {to_binary(result)}")


def main():
    print_truth_table("AND", AND)
    print_truth_table("OR", OR)
    print_truth_table("NOT", NOT, inputs=1)
    print_truth_table("NAND", NAND)
    print_truth_table("NOR", NOR)
    print_truth_table("XOR", XOR)
    print_truth_table("XNOR", XNOR)


if __name__ == "__main__":
    main()
