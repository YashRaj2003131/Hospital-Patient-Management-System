
def binary_search(patients, patient_id):

    # Create a sorted copy by Patient ID
    sorted_patients = sorted(
        patients,
        key=lambda patient: patient["id"]
    )

    left = 0
    right = len(sorted_patients) - 1

    # Search until the range is empty
    while left <= right:

        mid = (left + right) // 2

        if sorted_patients[mid]["id"] == patient_id:
            return sorted_patients[mid]

        elif sorted_patients[mid]["id"] < patient_id:
            left = mid + 1

        else:
            right = mid - 1

    return None
