
def linear_search(patients, search_value):

    search_value = str(search_value).strip()

    # Check patients one by one
    for patient in patients:

        # Search by Patient ID
        if str(patient["id"]) == search_value:
            return patient

        # Search by Patient Name
        if search_value.lower() in patient["name"].lower():
            return patient

    # Patient not found
    return None
