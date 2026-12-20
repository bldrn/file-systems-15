with open("persons.txt", "r", encoding="utf-8", newline="") as people_file:
    with open("50-years.txt", "w", encoding="utf-8", newline="") as under_50_file:
        with open("50+years.txt", "w", encoding="utf-8", newline="") as over_50_file:
            for person in people_file:
                age = int(person.rstrip("\r\n").split(",", 2)[1].strip())

                if age < 50:
                    under_50_file.write(person)
                elif age > 50:
                    over_50_file.write(person)
