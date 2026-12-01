def bubble_sort(patients):

    for i in range(len(patients)):

        for j in range(len(patients) - 1):

            if patients[j]["age"] > patients[j + 1]["age"]:

                patients[j], patients[j + 1] = patients[j + 1], patients[j]

    return patients


