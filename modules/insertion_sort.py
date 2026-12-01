

def insertion_sort(numbers):

    for i in range(1, len(numbers)):

        key = numbers[i]
        j = i - 1

        while j >= 0 and numbers[j]["id"] > key["id"]:

            numbers[j + 1] = numbers[j]

            j -= 1

        numbers[j + 1] = key


# Testing Insertion Sort with Patient Records

if __name__ == "__main__":

    patients = [
        {"id": 104, "name": "Amit"},
        {"id": 103, "name": "Priya"},
        {"id": 102, "name": "Sneha"},
        {"id": 101, "name": "Rahul"}
    ]

    insertion_sort(patients)

    print("Patients Sorted by ID:")

    for patient in patients:
        print(patient["id"], patient["name"])