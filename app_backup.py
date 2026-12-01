
import streamlit as st

from modules.patient_records import register_patient, patients
from modules.insertion_sort import insertion_sort
from modules.bubble_sort import bubble_sort
from modules.selection_sort import selection_sort
from modules.merge_sort import merge_sort
from modules.quick_sort import quick_sort
from modules.undo_stack import push_patient, pop_patient
from modules.linear_search import linear_search
from modules.binary_search import binary_search
from modules.queue_management import (
    add_to_queue,
    treat_next_patient,
    view_queue,
    patient_queue
)

from modules.priority_queue import (
    add_patient,
    treat_priority_patient,
    view_priority_queue,
    priority_queue
)


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Hospital Patient Management System",
    page_icon="🏥",
    layout="wide"
)


# ==================================================
# PAGE NAVIGATION
# ==================================================

if "current_page" not in st.session_state:
    st.session_state.current_page = "dashboard"


# ==================================================
# PATIENT REGISTRATION PAGE
# ==================================================

if st.session_state.current_page == "registration":

    st.title("👤 Patient Registration")
    st.write("Register a new hospital patient.")

    if st.button("⬅️ Back to Dashboard"):
        st.session_state.current_page = "dashboard"
        st.rerun()

    st.divider()

    st.subheader("Enter Patient Details")

    patient_name = st.text_input(
        "Patient Name",
        placeholder="Enter patient's full name"
    )

    patient_age = st.number_input(
        "Patient Age",
        min_value=1,
        max_value=120,
        step=1
    )

    patient_gender = st.selectbox(
        "Patient Gender",
        ["Select Gender", "Male", "Female", "Other"]
    )

    patient_phone = st.text_input(
        "Patient Phone Number",
        placeholder="Enter 10-digit phone number",
        max_chars=10
    )

    patient_disease = st.text_area(
        "Disease / Health Issue",
        placeholder="Describe the patient's health issue"
    )

    patient_priority = st.selectbox(
        "Patient Priority",
        ["Normal", "Emergency"]
    )

    # REGISTER PATIENT

    if st.button("Register Patient", use_container_width=True):

        errors = []

        if not patient_name.strip():
            errors.append("Patient Name cannot be empty.")

        if not 1 <= patient_age <= 120:
            errors.append("Patient Age must be between 1 and 120.")

        if patient_gender == "Select Gender":
            errors.append("Please select Patient Gender.")

        if not patient_phone.isdigit() or len(patient_phone) != 10:
            errors.append("Phone Number must contain exactly 10 digits.")

        if not patient_disease.strip():
            errors.append("Disease / Health Issue cannot be empty.")

        if patient_priority not in ["Normal", "Emergency"]:
            errors.append("Please select a valid Patient Priority.")

        # DISPLAY ERRORS

        if errors:

            for error in errors:
                st.error(error)

        else:

            patient = register_patient(
                patient_name.strip(),
                patient_age,
                patient_gender,
                patient_phone,
                patient_disease.strip(),
                patient_priority
            )

            # Add patient to Stack
            push_patient(patient)

            # Add patient to Normal Queue
            add_to_queue(patient)

            # Add patient to Priority Queue
            add_patient(patient)

            st.success("Patient registered successfully!")

            st.write("Patient ID:", patient["id"])
            st.write("Patient Name:", patient["name"])

    # ==================================================
    # UNDO LAST REGISTRATION
    # ==================================================

    st.divider()

    st.subheader("Undo Registration")

    if st.button("↩️ Undo Last Registration", use_container_width=True):

        last_patient = pop_patient()

        if last_patient is not None:

            # Remove from patient records
            if last_patient in patients:
                patients.remove(last_patient)

            # Remove from Normal Queue
            if last_patient in patient_queue:
                patient_queue.remove(last_patient)

            # Remove from Priority Queue
            priority_value = (
                1 if last_patient["priority"] == "Emergency" else 2
            )

            priority_entry = (priority_value, last_patient)

            if priority_entry in priority_queue:
                priority_queue.remove(priority_entry)

            st.success(
                f"Registration of {last_patient['name']} has been undone."
            )

            st.rerun()

        else:

            st.warning("No registration available to undo.")


# ==================================================
# SORTING ALGORITHMS PAGE
# ==================================================

elif st.session_state.current_page == "sorting":

    st.title("🔢 Sorting Algorithms")

    if st.button("⬅️ Back to Dashboard"):
        st.session_state.current_page = "dashboard"
        st.rerun()

    st.divider()

    st.subheader("Available Sorting Algorithms")

    # INSERTION SORT

    st.write("Sort all registered patients by Patient ID.")

    if st.button("Run Insertion Sort", use_container_width=True):

        if len(patients) == 0:

            st.warning("No patient records available to sort.")

        else:

            sorted_patients = patients.copy()

            insertion_sort(sorted_patients)

            st.success("Patients sorted successfully!")

            st.subheader("Patients Sorted by ID")

            st.table(sorted_patients)

    st.divider()

    # BUBBLE SORT

    st.write("Sort all registered patients by Age (Youngest to Oldest).")

    if st.button("Run Bubble Sort", use_container_width=True):

        if len(patients) == 0:

            st.warning("No patient records available to sort.")

        else:

            sorted_patients = patients.copy()

            bubble_sort(sorted_patients)

            st.success("Patients sorted successfully!")

            st.subheader("Patients Sorted by Age")

            st.table(sorted_patients)

    st.divider()

    # SELECTION SORT

    st.write(
        "Sort waiting patients by waiting time (Longest Waiting First)."
    )

    if st.button("Run Selection Sort", use_container_width=True):

        if len(patients) == 0:

            st.warning("No patient records available.")

        else:

            sorted_patients = patients.copy()

            selection_sort(sorted_patients)

            st.success("Waiting patients sorted successfully!")

            st.subheader("Waiting Patients - Longest Waiting First")

            st.table(sorted_patients)

    st.divider()

    # MERGE SORT

    st.write("Sort patients alphabetically by name (A–Z).")

    if st.button("Run Merge Sort", use_container_width=True):

        if len(patients) == 0:

            st.warning("No patient records available.")

        else:

            sorted_patients = merge_sort(patients.copy())

            st.success("Patients sorted alphabetically!")

            st.subheader("Patients Sorted by Name (A–Z)")

            st.table(sorted_patients)

    st.divider()

    # QUICK SORT

    st.subheader("Quick Sort - Emergency Priority")

    st.write("Display Emergency patients before Normal patients.")

    if st.button("Run Quick Sort", use_container_width=True):

        if len(patients) == 0:

            st.warning("No patient records available.")

        else:

            sorted_patients = quick_sort(patients.copy())

            st.success("Patients sorted by emergency priority!")

            st.table(sorted_patients)


# ==================================================
# QUEUE MANAGEMENT PAGE
# ==================================================

elif st.session_state.current_page == "queue":

    st.title("⏳ Queue Management")

    if st.button("⬅️ Back to Dashboard"):
        st.session_state.current_page = "dashboard"
        st.rerun()

    st.divider()

    st.subheader("Patients Waiting for Treatment")

    if len(patient_queue) == 0:

        st.info("No patients are currently waiting.")

    else:

        st.write("Waiting Queue (First In, First Out)")

        for index, patient in enumerate(view_queue(), start=1):

            st.write(
                f"{index}. {patient['name']} - "
                f"Patient ID: {patient['id']}"
            )

    st.divider()

    st.subheader("Treat Next Patient")

    if st.button("Treat Next Patient", use_container_width=True):

        treated_patient = treat_next_patient()

        if treated_patient is not None:

            # Also remove the patient from Priority Queue
            priority_value = (
                1 if treated_patient["priority"] == "Emergency" else 2
            )

            priority_entry = (priority_value, treated_patient)

            if priority_entry in priority_queue:
                priority_queue.remove(priority_entry)

            st.success(
                f"{treated_patient['name']} "
                f"(ID: {treated_patient['id']}) "
                "has been sent for treatment."
            )

            st.rerun()

        else:

            st.warning("No patients available in the queue.")


# ==================================================
# EMERGENCY MANAGEMENT PAGE
# ==================================================

elif st.session_state.current_page == "emergency":

    st.title("🚨 Emergency Patient Management")

    if st.button("⬅️ Back to Dashboard"):
        st.session_state.current_page = "dashboard"
        st.rerun()

    st.divider()

    st.subheader("Patients Ordered by Priority")

    emergency_patients = view_priority_queue()

    if emergency_patients:

        st.table([
            {
                "Patient ID": patient["id"],
                "Name": patient["name"],
                "Age": patient["age"],
                "Disease": patient["disease"],
                "Priority": patient["priority"]
            }
            for patient in emergency_patients
        ])

        st.divider()

        if st.button(
            "🚨 Treat Highest Priority Patient",
            use_container_width=True
        ):

            treated_patient = treat_priority_patient()

            if treated_patient is not None:

                # Also remove the patient from Normal Queue
                if treated_patient in patient_queue:
                    patient_queue.remove(treated_patient)

                st.success(
                    f"Patient {treated_patient['name']} "
                    "treated successfully!"
                )

                st.rerun()

    else:

        st.info("No patients waiting for treatment.")


# ==================================================
# SEARCH PATIENT PAGE - LINEAR SEARCH
# ==================================================

elif st.session_state.current_page == "search":

    st.title("🔍 Search Patient")

    if st.button("⬅️ Back to Dashboard"):
        st.session_state.current_page = "dashboard"
        st.rerun()

    st.divider()

    st.write("Search patients using Patient ID or Patient Name.")

    search_value = st.text_input(
        "Enter Patient ID or Name",
        placeholder="Example: 101 or Rahul"
    )

    if st.button("Search Patient", use_container_width=True):

        if not search_value.strip():

            st.warning("Please enter a Patient ID or Name.")

        else:

            result = linear_search(patients, search_value)

            if result is not None:

                st.success("Patient found successfully!")

                st.subheader("Patient Details")

                st.write("Patient ID:", result["id"])
                st.write("Name:", result["name"])
                st.write("Age:", result["age"])
                st.write("Gender:", result["gender"])
                st.write("Phone:", result["phone"])
                st.write("Disease:", result["disease"])
                st.write("Priority:", result["priority"])

            else:

                st.error("Patient not found.")


# ==================================================
# PATIENT RECORDS PAGE - BINARY SEARCH
# ==================================================

elif st.session_state.current_page == "records":

    st.title("📋 Patient Records")

    if st.button("⬅️ Back to Dashboard"):
        st.session_state.current_page = "dashboard"
        st.rerun()

    st.divider()

    st.subheader("Search Patient by ID using Binary Search")

    patient_id = st.number_input(
        "Enter Patient ID",
        min_value=1,
        step=1
    )

    if st.button("Search Patient Record", use_container_width=True):

        result = binary_search(patients, patient_id)

        if result is not None:

            st.success("Patient record found!")

            st.write("Patient ID:", result["id"])
            st.write("Name:", result["name"])
            st.write("Age:", result["age"])
            st.write("Gender:", result["gender"])
            st.write("Phone:", result["phone"])
            st.write("Disease:", result["disease"])
            st.write("Priority:", result["priority"])

        else:

            st.error("Patient record not found.")

    st.divider()

    st.subheader("All Registered Patients")

    if patients:
        st.table(patients)
    else:
        st.info("No patient records available.")




# ==================================================
# DASHBOARD PAGE
# ==================================================

else:

    st.title("🏥 Hospital Patient Management System")

    st.write(
        "Manage patient records, emergency cases and hospital operations."
    )

    st.divider()

    st.header("Hospital Dashboard")

    # DASHBOARD STATISTICS

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric("Total Patients", len(patients))

    with col2:

        emergency_count = sum(
            1 for p in patient_queue
            if p["priority"] == "Emergency"
        )

        st.metric("Emergency Patients", emergency_count)

    with col3:

        st.metric("Patients Waiting", len(patient_queue))

    with col4:

        st.metric("Patients Treated", 0)

    st.divider()

    st.subheader("Hospital Management Modules")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "👤 Patient Registration",
            use_container_width=True
        ):

            st.session_state.current_page = "registration"
            st.rerun()

        if st.button("🔍 Search Patient", use_container_width=True):
            st.session_state.current_page = "search"
            st.rerun()

        if st.button("📋 Patient Records", use_container_width=True):
            st.session_state.current_page = "records"
            st.rerun()

    with col2:

        if st.button(
            "🚨 Emergency Management",
            use_container_width=True
        ):

            st.session_state.current_page = "emergency"
            st.rerun()

        if st.button(
            "🔢 Sorting Algorithms",
            use_container_width=True
        ):

            st.session_state.current_page = "sorting"
            st.rerun()

        if st.button(
            "⏳ Queue Management",
            use_container_width=True
        ):

            st.session_state.current_page = "queue"
            st.rerun()
