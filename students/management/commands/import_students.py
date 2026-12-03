import csv
from datetime import datetime
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import IntegrityError, transaction

from students.models import Student


class Command(BaseCommand):
    help = "Import student records from a CSV file"

    def handle(self, *args, **options):
        csv_file = Path("student_records_500.csv")

        if not csv_file.exists():
            raise CommandError(f"CSV file not found: {csv_file}")

        students = []
        seen_ids = set()
        seen_emails = set()

        with csv_file.open("r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            required_columns = {
                "student_id", "first_name", "last_name", "email",
                "date_of_birth", "gender", "phone", "city",
                "course", "department", "academic_year",
                "admission_date", "status",
            }

            if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
                raise CommandError("CSV file is missing required columns.")

            for row_number, row in enumerate(reader, start=2):
                try:
                    student_id = row["student_id"].strip()
                    email = row["email"].strip().lower()

                    if not student_id or not email:
                        raise ValueError("Student ID and email are required.")

                    if student_id in seen_ids or email in seen_emails:
                        raise ValueError("Duplicate student ID or email in CSV.")

                    seen_ids.add(student_id)
                    seen_emails.add(email)

                    students.append(
                        Student(
                            student_id=student_id,
                            first_name=row["first_name"].strip(),
                            last_name=row["last_name"].strip(),
                            email=email,
                            date_of_birth=datetime.strptime(
                                row["date_of_birth"], "%Y-%m-%d"
                            ).date(),
                            gender=row["gender"].strip(),
                            phone=row["phone"].strip(),
                            city=row["city"].strip(),
                            course=row["course"].strip(),
                            department=row["department"].strip(),
                            academic_year=row["academic_year"].strip(),
                            admission_date=datetime.strptime(
                                row["admission_date"], "%Y-%m-%d"
                            ).date(),
                            status=row["status"].strip(),
                        )
                    )

                except (ValueError, KeyError) as error:
                    raise CommandError(
                        f"Invalid data at CSV row {row_number}: {error}"
                    )

        try:
            with transaction.atomic():
                Student.objects.bulk_create(students, batch_size=100)

        except IntegrityError as error:
            raise CommandError(
                f"Database import failed. Check for existing IDs or emails: {error}"
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully imported {len(students)} student records."
            )
        )