from datetime import datetime

patients = []
next_patient_id = 101

def register_patient(name, age, gender, phone, disease, priority):

    global next_patient_id

    patient = {
        "id": next_patient_id,
        "name": name,
        "age": age,
        "gender": gender,
        "phone": phone,
        "disease": disease,
        "priority": priority,
        "waiting_time": 0,
        "registered_at": datetime.now()
    }

    patients.append(patient)
    next_patient_id += 1

    return patient