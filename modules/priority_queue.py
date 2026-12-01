
# Priority Queue for Emergency Patient Management

priority_queue = []


def add_patient(patient):

    if patient["priority"] == "Emergency":
        priority = 1
    else:
        priority = 2

    priority_queue.append((priority, patient))


def treat_priority_patient():

    if len(priority_queue) == 0:
        return None

    # Find patient with highest priority
    highest_index = 0

    for i in range(1, len(priority_queue)):

        if priority_queue[i][0] < priority_queue[highest_index][0]:
            highest_index = i

    # Remove and return highest-priority patient
    return priority_queue.pop(highest_index)[1]


def view_priority_queue():

    sorted_queue = sorted(priority_queue, key=lambda item: item[0])

    return [patient for priority, patient in sorted_queue]
