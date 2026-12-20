import csv


# გახსენით სტუდენტების საწყისი CSV ფაილი წასაკითხად.
with open("students.csv", "r", newline="", encoding="utf-8") as input_file:
    # წაიკითხეთ თითოეული სტრიქონი ლექსიკონად, სათაურის სვეტების გამოყენებით.
    reader = csv.DictReader(input_file)

    # დარწმუნდით, რომ ფაილში სათაურის ხაზი არსებობს.
    if reader.fieldnames is None:
        raise ValueError("students.csv ფაილში სათაურის ხაზი ვერ მოიძებნა.")

    # დარწმუნდით, რომ ქულის სვეტს Grade ეწოდება.
    if "Grade" not in reader.fieldnames:
        raise ValueError("students.csv ფაილში Grade სვეტი ვერ მოიძებნა.")

    # შექმენით ან თავიდან ჩაწერეთ წარუმატებელი სტუდენტების ფაილი.
    with open("failed_students.csv", "w", newline="", encoding="utf-8") as failed_file:
        # შექმენით ან თავიდან ჩაწერეთ წარმატებული სტუდენტების ფაილი.
        with open(
            "passed_students.csv", "w", newline="", encoding="utf-8"
        ) as passed_file:
            # მოამზადეთ DictWriter-ები იგივე სვეტებით, რაც საწყის ფაილშია.
            failed_writer = csv.DictWriter(failed_file, fieldnames=reader.fieldnames)
            passed_writer = csv.DictWriter(passed_file, fieldnames=reader.fieldnames)

            # ჩაწერეთ სვეტების სათაურები ორივე ახალ ფაილში.
            failed_writer.writeheader()
            passed_writer.writeheader()

            # დაამუშავეთ ყველა სტუდენტის ჩანაწერი.
            for student in reader:
                # Grade ტექსტიდან რიცხვად გარდაქმენით.
                grade = float(student["Grade"])

                # 50-ზე ნაკლები ქულის მქონე სტუდენტი ჩაწერეთ ჩავარდნილების ფაილში.
                if grade < 50:
                    failed_writer.writerow(student)
                # 50-ზე მეტი ქულის მქონე სტუდენტი ჩაწერეთ ჩაბარებულების ფაილში.
                elif grade > 50:
                    passed_writer.writerow(student)
                # ზუსტად 50 ქულა არც ერთ ფაილში არ ჩაიწერება.
