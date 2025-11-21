def main():
    new_list = read_list("provinces.txt")
    print(new_list)

    new_list.pop(0)

    new_list.pop()

    for i in range (len(new_list)):
        if new_list[i] == "AB":
            new_list[i] = "Alberta"
    print(new_list)

    count = new_list.count("Alberta")

    print(f"Alberta was found {count} times")


def read_list(filename):
    new_list = []

    with open(filename, "rt") as text_file:
        for line in text_file:

            new_line = line.strip()
            
            new_list.append(new_line)
            
    return new_list

if __name__ == "__main__":
    main()


