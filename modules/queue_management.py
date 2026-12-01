
# Queue for Patient Waiting Management

patient_queue = []


def add_to_queue(patient):
    patient_queue.append(patient)


def treat_next_patient():

    if len(patient_queue) > 0:
        return patient_queue.pop(0)

    return None


def view_queue():
    return patient_queue
