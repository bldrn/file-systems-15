import csv


def write_people_to_csv(number: int) -> None:
    # გახსენით CSV ფაილი ჩასაწერად.
    with open("persons.csv", "w", newline="", encoding="utf-8") as csv_file:
        # მიუთითეთ სვეტების სახელები საჭირო თანმიმდევრობით.
        fieldnames = ["ID", "first_name", "last_name", "age"]

        # შექმენით DictWriter და ჩაწერეთ სათაურის ხაზი.
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()

        # მომხმარებელს მოთხოვნილი რაოდენობის ჯერ შეეკითხეთ მონაცემები.
        for person_id in range(1, number + 1):
            first_name = input("შეიყვანეთ სახელი: ")
            last_name = input("შეიყვანეთ გვარი: ")

            # ასაკი თავიდან მოითხოვეთ, სანამ მთელი რიცხვი არ იქნება შეყვანილი.
            while True:
                try:
                    age = int(input("შეიყვანეთ ასაკი: "))
                    break
                except ValueError:
                    print("ასაკი მთელი რიცხვი უნდა იყოს. სცადეთ თავიდან.")

            # ჩაწერეთ ერთი ადამიანის ინფორმაცია CSV ფაილში.
            writer.writerow(
                {
                    "ID": person_id,
                    "first_name": first_name,
                    "last_name": last_name,
                    "age": age,
                }
            )


# მოითხოვეთ ჩანაწერების რაოდენობა და გაუშვით ფუნქცია.
if __name__ == "__main__":
    count = int(input("შეიყვანეთ ადამიანების რაოდენობა: "))
    write_people_to_csv(count)
