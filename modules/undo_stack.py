
# Stack for Undo Operation

undo_stack = []


def push_patient(patient):
    undo_stack.append(patient)


def pop_patient():
    if len(undo_stack) > 0:
        return undo_stack.pop()

    return None
