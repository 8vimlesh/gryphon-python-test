f= open("report.txt", "w")
f.write("Rahul, 85")
f.write("\nPriya, 92")
f.write("\nAnkit, 78")
f.write("\nSneha, 92")
f.write("\nAmit, 65")

f.close()

try:
    f = open("report.txt", "r")
    lines = f.readlines()
    for line in lines:
        name, score = line.strip().split(", ")
        score = int(score)
        if score < 80:
            print(f"{name} has failed the exam.")
        else:
            print(f"{name} has passed the exam.")
    f.close()
except FileNotFoundError:
    print("File not found.")
except Exception as e:
    print(f"An error occurred: {e}")
