import json
from datetime import datetime

FILE_NAME = "applications.json"

VALID_STAGES = [
    "Applied",
    "Screening",
    "Interview",
    "Selected",
    "Rejected"
]


def load_applications():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []


def save_applications():
    with open(FILE_NAME, "w") as file:
        json.dump(applications, file, indent=4)


def generate_id():

    if not applications:
        return "A001"

    numbers = []

    for application in applications:
        app_id = application["id"]

        if app_id.startswith("A"):
            numbers.append(int(app_id[1:]))

    next_number = max(numbers) + 1

    return f"A{next_number:03d}"


def add_application():

    print("\n----- ADD APPLICATION -----")

    company = input("Enter company name: ").strip()
    role = input("Enter job role: ").strip()
    date_applied = input("Enter application date (YYYY-MM-DD): ").strip()

    print("\nAvailable stages:")
    print("1. Applied")
    print("2. Screening")
    print("3. Interview")
    print("4. Selected")
    print("5. Rejected")

    stage_choice = input("Enter stage number: ").strip()

    if not company:
        print("Company name cannot be empty.")
        return

    if not role:
        print("Job role cannot be empty.")
        return
    try:
        datetime.strptime(date_applied, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD format.")
        return

  
    if not stage_choice.isdigit():
        print("Invalid stage.")
        return

    stage_choice = int(stage_choice)

    if stage_choice < 1 or stage_choice > 5:
        print("Invalid stage.")
        return

    stage = VALID_STAGES[stage_choice - 1]

    for application in applications:

        if (
            application["company"].lower() == company.lower()
            and application["role"].lower() == role.lower()
        ):
            print("This application already exists.")
            return

    application = {
        "id": generate_id(),
        "company": company,
        "role": role,
        "date_applied": date_applied,
        "stage": stage,
        "follow_up_date": "",
        "outcome": "Pending"
    }

    applications.append(application)

    save_applications()

    print("\nApplication added successfully!")
    print("Application ID:", application["id"])


def view_applications():

    print("\n========== JOB APPLICATIONS ==========")

    if not applications:
        print("No applications available.")
        return

    for application in applications:

        print("\nID            :", application["id"])
        print("Company       :", application["company"])
        print("Role          :", application["role"])
        print("Date Applied  :", application["date_applied"])
        print("Stage         :", application["stage"])
        print("Follow-up     :", application["follow_up_date"] or "Not set")
        print("Outcome       :", application["outcome"])
        print("--------------------------------------")


def search_application():

    print("\n----- SEARCH APPLICATION -----")

    keyword = input(
        "Enter company name or job role to search: "
    ).strip().lower()

    found = False

    for application in applications:

        if (
            keyword in application["company"].lower()
            or keyword in application["role"].lower()
        ):

            print("\nApplication Found!")
            print("ID      :", application["id"])
            print("Company :", application["company"])
            print("Role    :", application["role"])
            print("Date    :", application["date_applied"])
            print("Stage   :", application["stage"])

            found = True

    if not found:
        print("No matching application found.")



def update_application():

    print("\n----- UPDATE APPLICATION -----")

    app_id = input("Enter application ID: ").strip().upper()

    for application in applications:

        if application["id"] == app_id:

            print("\nCurrent details:")
            print("Company:", application["company"])
            print("Role:", application["role"])
            print("Stage:", application["stage"])

            print("\nAvailable stages:")
            print("1. Applied")
            print("2. Screening")
            print("3. Interview")
            print("4. Selected")
            print("5. Rejected")

            stage_choice = input(
                "Enter new stage number: "
            ).strip()

            if not stage_choice.isdigit():
                print("Invalid stage.")
                return

            stage_choice = int(stage_choice)

            if stage_choice < 1 or stage_choice > 5:
                print("Invalid stage.")
                return

            application["stage"] = VALID_STAGES[stage_choice - 1]

            follow_up = input(
                "Enter follow-up date (YYYY-MM-DD) or press Enter to skip: "
            ).strip()

            if follow_up:

                try:
                    datetime.strptime(
                        follow_up,
                        "%Y-%m-%d"
                    )

                    application["follow_up_date"] = follow_up

                except ValueError:
                    print("Invalid follow-up date.")
                    return

            outcome = input(
                "Enter outcome (Pending/Selected/Rejected): "
            ).strip()

            if outcome:
                application["outcome"] = outcome.title()

            save_applications()

            print("\nApplication updated successfully!")

            return

    print("Application ID not found.")



def delete_application():

    print("\n----- DELETE APPLICATION -----")

    app_id = input("Enter application ID: ").strip().upper()

    for application in applications:

        if application["id"] == app_id:

            applications.remove(application)

            save_applications()

            print("Application deleted successfully.")

            return

    print("Application ID not found.")


def filter_by_stage():

    print("\n----- FILTER APPLICATIONS -----")

    print("1. Applied")
    print("2. Screening")
    print("3. Interview")
    print("4. Selected")
    print("5. Rejected")

    choice = input("Enter stage number: ").strip()

    if not choice.isdigit():
        print("Invalid choice.")
        return

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Invalid choice.")
        return

    selected_stage = VALID_STAGES[choice - 1]

    found = False

    for application in applications:

        if application["stage"] == selected_stage:

            print("\nID      :", application["id"])
            print("Company :", application["company"])
            print("Role    :", application["role"])
            print("Stage   :", application["stage"])
            print("------------------------")

            found = True

    if not found:
        print("No applications in this stage.")


def show_statistics():

    print("\n========== APPLICATION STATISTICS ==========")

    total = len(applications)

    applied = 0
    screening = 0
    interview = 0
    selected = 0
    rejected = 0

    for application in applications:

        if application["stage"] == "Applied":
            applied += 1

        elif application["stage"] == "Screening":
            screening += 1

        elif application["stage"] == "Interview":
            interview += 1

        elif application["stage"] == "Selected":
            selected += 1

        elif application["stage"] == "Rejected":
            rejected += 1

    print("Total Applications :", total)
    print("Applied            :", applied)
    print("Screening          :", screening)
    print("Interview          :", interview)
    print("Selected           :", selected)
    print("Rejected           :", rejected)


def main():

    while True:

        print("\n======================================")
        print("       JOB APPLICATION TRACKER")
        print("======================================")

        print("1. Add Application")
        print("2. View Applications")
        print("3. Search Application")
        print("4. Update Application")
        print("5. Delete Application")
        print("6. Filter by Stage")
        print("7. Show Statistics")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            add_application()

        elif choice == "2":

            view_applications()

        elif choice == "3":

            search_application()

        elif choice == "4":

            update_application()

        elif choice == "5":

            delete_application()

        elif choice == "6":

            filter_by_stage()

        elif choice == "7":

            show_statistics()

        elif choice == "8":

            print("\nThank you for using Job Application Tracker!")
            break

        else:

            print("\nInvalid choice. Please enter 1-8.")

applications = load_applications()
main()