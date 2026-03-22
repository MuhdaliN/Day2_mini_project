with open("record.txt", "w") as f:
    f.write("Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua")

with open("record.txt", "r") as f:
    print(f.read())