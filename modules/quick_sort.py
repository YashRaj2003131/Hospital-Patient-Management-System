
def quick_sort(patients):

    if len(patients) <= 1:
        return patients

    pivot = patients[len(patients) // 2]

    def priority_rank(patient):
        return 0 if patient["priority"] == "Emergency" else 1

    pivot_rank = priority_rank(pivot)

    left = []
    middle = []
    right = []

    for patient in patients:

        rank = priority_rank(patient)

        if rank < pivot_rank:
            left.append(patient)

        elif rank > pivot_rank:
            right.append(patient)

        else:
            middle.append(patient)

    return quick_sort(left) + middle + quick_sort(right)
