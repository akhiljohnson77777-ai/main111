import requests

def get_fact(url): 
    response = requests.get(url)

    if response.status_code == 200:
        fact_data = response.json()
        fact = fact_data.get("text")   # safer

        if fact:
            print(f"Did you know? {fact}")
        else:
            print("No fact found 😐")
    else:
        print("Failed to fetch fact")

while True:
    print("\n--- Random Fact Generator ---")
    print("1. General")
    print("2. Technology")
    print("3. History")
    print("4. Science")
    print("0. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        get_fact("https://uselessfacts.jsph.pl/random.json?language=en")

    elif choice == "2":
        get_fact("https://uselessfacts.jsph.pl/category/Technology.json?language=en")

    elif choice == "3":
        get_fact("https://uselessfacts.jsph.pl/category/History.json?language=en")

    elif choice == "4":
        get_fact("https://uselessfacts.jsph.pl/category/Science.json?language=en")

    elif choice == "0":
        print("Bye 👋")
        break


    else:
        print("Invalid choice, try again.")


    again = input("\nAnother fact? (yes/no): ").lower()
    if again != "y" or "yes":
        print("Okay, see you 👋")
        break