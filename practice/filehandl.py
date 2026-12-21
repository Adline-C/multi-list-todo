with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("First line\n")
    file.writelines(["Second line\n", "Third line\n"])
with open("sample.txt", "a", encoding="utf-8") as file:
    file.write("Fourth line\n")
with open("sample.txt", "r", encoding="utf-8") as file:
        cou=0
        wc=0
        for line in file:
            cou+=1
            for word in line.split():
                 wc+=1
        print(f"Count of lines: {cou}")
        print(f"Count of words: {wc}")