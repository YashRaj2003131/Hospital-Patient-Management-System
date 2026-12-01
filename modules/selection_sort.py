
from datetime import datetime

def selection_sort(patients):

    # Calculate waiting time
    for patient in patients:

        if "registered_at" not in patient:
            patient["registered_at"] = datetime.now()

        waiting_duration = datetime.now() - patient["registered_at"]

        patient["waiting_time"] = max(
            0, int(waiting_duration.total_seconds() // 60)
        )

    # Selection Sort: Longest waiting first
    for i in range(len(patients)):

        max_index = i

        for j in range(i + 1, len(patients)):

            if patients[j].get("waiting_time", 0) > patients[max_index].get("waiting_time", 0):
                max_index = j

        patients[i], patients[max_index] = patients[max_index], patients[i]

    return patients
