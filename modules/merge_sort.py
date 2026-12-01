
def merge_sort(patients):

    if len(patients) <= 1:
        return patients

    mid = len(patients) // 2

    left = merge_sort(patients[:mid])
    right = merge_sort(patients[mid:])

    return merge(left, right)


def merge(left, right):

    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i]["name"].lower() <= right[j]["name"].lower():
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result
