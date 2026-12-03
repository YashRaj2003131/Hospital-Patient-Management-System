import html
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

from ui_theme import (
    apply_theme, render_brand, page_title, patient_card,
    show_table, dashboard_hero, module_card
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
# SESSION STATE
# ==================================================

if "current_page" not in st.session_state:
    st.session_state.current_page = "dashboard"

if "show_undo_dialog" not in st.session_state:
    st.session_state.show_undo_dialog = False

apply_theme()


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

page_options = {
    "🏠 Dashboard": "dashboard",
    "👤 Patient Registration": "registration",
    "🔍 Search Patient": "search",
    "📋 Patient Records": "records",
    "🚨 Emergency Management": "emergency",
    "⏳ Queue Management": "queue",
    "🔢 Sorting Algorithms": "sorting"
}

render_brand()

page_labels = list(page_options.keys())

current_label = next(
    (
        label for label, page in page_options.items()
        if page == st.session_state.current_page
    ),
    "🏠 Dashboard"
)

selected_label = st.sidebar.radio(
    "MAIN MENU",
    page_labels,
    index=page_labels.index(current_label)
)

st.session_state.current_page = page_options[selected_label]

st.sidebar.divider()
st.sidebar.caption("Hospital Patient Management System")


# ==================================================
# UNDO REGISTRATION FUNCTION
# ==================================================

def undo_last_registration():

    last_patient = pop_patient()

    if last_patient is None:
        return None

    # Remove from patient records
    if last_patient in patients:
        patients.remove(last_patient)

    # Remove from normal queue
    if last_patient in patient_queue:
        patient_queue.remove(last_patient)

    # Remove from priority queue
    priority_value = (
        1 if last_patient["priority"] == "Emergency" else 2
    )

    priority_entry = (priority_value, last_patient)

    if priority_entry in priority_queue:
        priority_queue.remove(priority_entry)

    return last_patient


# ==================================================
# PATIENT REGISTRATION PAGE
# ==================================================

if st.session_state.current_page == "registration":

    with st.container(key="registration-page"):

        # Page heading
        st.markdown(
            """
            <div class="registration-heading">
                <div class="registration-icon">✚</div>
                <div>
                    <h1>Patient Registration</h1>
                    <p>
                        Enter patient details to create a new hospital record.
                    </p>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Back to Dashboard
        if st.button(
            "← Back to Dashboard",
            key="registration_back"
        ):
            st.session_state.current_page = "dashboard"
            st.rerun()

        st.write("")

        # Registration card
        with st.container(
            border=True,
            key="registration-form-card"
        ):

            st.markdown(
                """
                <div class="registration-section-title">
                    <span>＋</span>
                    <div>
                        <h3>Patient Information</h3>
                        <p>Fields marked with * are required.</p>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            registered_patient = None

            with st.form("patient_registration_form"):

                # Patient Name and Age
                col1, col2 = st.columns(2)

                with col1:
                    patient_name = st.text_input(
                        "Patient Name *",
                        placeholder="Enter patient's full name"
                    )

                with col2:
                    patient_age = st.number_input(
                        "Patient Age *",
                        min_value=1,
                        max_value=120,
                        value=1,
                        step=1
                    )

                # Patient Gender and Phone
                col3, col4 = st.columns(2)

                with col3:
                    patient_gender = st.selectbox(
                        "Patient Gender *",
                        [
                            "Select Gender",
                            "Male",
                            "Female",
                            "Other"
                        ]
                    )

                with col4:
                    patient_phone = st.text_input(
                        "Patient Phone Number *",
                        placeholder="Enter 10-digit phone number",
                        max_chars=10
                    )

                # Disease / Health Issue
                patient_disease = st.text_area(
                    "Disease / Health Issue *",
                    placeholder="Describe the patient's health issue...",
                    height=110
                )

                # Priority selection
                st.markdown(
                    '<div class="priority-heading">'
                    'Patient Priority *</div>',
                    unsafe_allow_html=True
                )

                patient_priority = st.radio(
                    "Choose patient priority",
                    ["Normal", "Medium", "Emergency"],
                    horizontal=True,
                    label_visibility="collapsed"
                )

                st.write("")

                submitted = st.form_submit_button(
                    "＋  Register Patient",
                    use_container_width=True,
                    type="primary"
                )

                if submitted:

                    errors = []

                    if not patient_name.strip():
                        errors.append(
                            "Patient Name cannot be empty."
                        )

                    if not 1 <= patient_age <= 120:
                        errors.append(
                            "Patient Age must be between 1 and 120."
                        )

                    if patient_gender == "Select Gender":
                        errors.append(
                            "Please select Patient Gender."
                        )

                    if (
                        not patient_phone.isdigit()
                        or len(patient_phone) != 10
                    ):
                        errors.append(
                            "Phone Number must contain exactly 10 digits."
                        )

                    if not patient_disease.strip():
                        errors.append(
                            "Disease / Health Issue cannot be empty."
                        )

                    if patient_priority not in [
                        "Normal", "Medium", "Emergency"
                    ]:
                        errors.append(
                            "Please select a valid Patient Priority."
                        )

                    # Display validation errors
                    if errors:

                        for error in errors:
                            st.error(error)

                    else:

                        # Register patient
                        registered_patient = register_patient(
                            patient_name.strip(),
                            patient_age,
                            patient_gender,
                            patient_phone,
                            patient_disease.strip(),
                            patient_priority
                        )

                        # Add patient to undo stack
                        push_patient(registered_patient)

                        # Add patient to normal queue
                        add_to_queue(registered_patient)

                        # Add patient to priority queue
                        add_patient(registered_patient)

            # Registration success notification
            # Registration success notification and patient details
            
            # Registration success notification and patient details
            # Registration success notification
            if registered_patient is not None:
                st.success(
                    "Patient registered successfully!"
                )

                st.toast(
                    "New patient registered successfully!",
                    icon="✅"
                )

                patient_card(registered_patient)


        # ==================================================
        # UNDO REGISTRATION CARD
        # ==================================================

        st.write("")

        with st.container(
            border=True,
            key="undo-registration-card"
        ):

            st.markdown(
                """
                <div class="undo-heading">
                    <div class="undo-icon">↶</div>
                    <div>
                        <h3>Undo Last Registration</h3>
                        <p>
                            Remove the most recently registered patient
                            if the entry was made by mistake.
                        </p>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                "Undo Last Registration",
                key="undo_registration_button",
                use_container_width=True
            ):
                st.session_state.show_undo_dialog = True

        # Confirmation dialog
        @st.dialog("Confirm Undo Registration")
        def confirm_undo_registration():

            st.warning(
                "Are you sure you want to undo the last patient registration?"
            )

            st.write(
                "This will remove the patient from patient records, "
                "the waiting queue, and the priority queue."
            )

            confirm_col, cancel_col = st.columns(2)

            with confirm_col:

                if st.button(
                    "Yes, Undo Registration",
                    type="primary",
                    use_container_width=True,
                    key="confirm_undo_registration"
                ):

                    last_patient = undo_last_registration()

                    st.session_state.show_undo_dialog = False

                    if last_patient is not None:

                        st.success(
                            f"Registration of {last_patient['name']} "
                            "has been undone."
                        )

                        st.toast(
                            "Registration successfully undone.",
                            icon="↩️"
                        )

                    else:

                        st.warning(
                            "No registration available to undo."
                        )

                    st.rerun()

            with cancel_col:

                if st.button(
                    "Cancel",
                    use_container_width=True,
                    key="cancel_undo_registration"
                ):
                    st.session_state.show_undo_dialog = False
                    st.rerun()

        if st.session_state.show_undo_dialog:
            confirm_undo_registration()


# ==================================================
# SORTING ALGORITHMS PAGE
# ==================================================


elif st.session_state.current_page == "sorting":

    with st.container(key="sorting-page"):

        # Page heading
        st.markdown(
            """
            <div class="sorting-heading">
                <div class="sorting-heading-icon">⇅</div>
                <div>
                    <h1>Sorting Algorithms</h1>
                    <p>Sort and organize patient records efficiently using
                    different sorting techniques.</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button("← Back to Dashboard", key="sorting_back"):
            st.session_state.current_page = "dashboard"
            st.rerun()

        st.markdown(
            """
            <div class="sorting-section-heading">
                <h3>Available Sorting Algorithms</h3>
                <p>Choose an algorithm to organize your patient records.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # First row: Insertion Sort and Bubble Sort
        col1, col2 = st.columns(2, gap="large")

        # INSERTION SORT
        with col1:
            with st.container(border=True, key="sort-insertion-card"):

                st.markdown(
                    """
                    <div class="sort-card-heading">
                        <div class="sort-icon">↕</div>
                        <div>
                            <h3>Insertion Sort</h3>
                            <span class="sort-tag">Patient ID</span>
                        </div>
                    </div>
                    <p class="sort-description">
                        Organizes all registered patients by Patient ID
                        in ascending order.
                    </p>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    "Run Insertion Sort",
                    key="run_insertion",
                    use_container_width=True,
                    type="primary"
                ):
                    if not patients:
                        st.warning("No patient records available to sort.")
                    else:
                        try:
                            with st.spinner("Executing Insertion Sort..."):
                                sorted_patients = patients.copy()
                                insertion_sort(sorted_patients)

                            st.success("Insertion Sort completed successfully!")
                            st.markdown("**Patients sorted by Patient ID**")
                            show_table(sorted_patients)

                        except Exception as e:
                            st.error(f"Unable to sort patients: {e}")

        # BUBBLE SORT
        with col2:
            with st.container(border=True, key="sort-bubble-card"):

                st.markdown(
                    """
                    <div class="sort-card-heading">
                        <div class="sort-icon">◉</div>
                        <div>
                            <h3>Bubble Sort</h3>
                            <span class="sort-tag">Patient Age</span>
                        </div>
                    </div>
                    <p class="sort-description">
                        Arranges patients from youngest to oldest
                        based on their age.
                    </p>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    "Run Bubble Sort",
                    key="run_bubble",
                    use_container_width=True,
                    type="primary"
                ):
                    if not patients:
                        st.warning("No patient records available to sort.")
                    else:
                        try:
                            with st.spinner("Executing Bubble Sort..."):
                                sorted_patients = patients.copy()
                                bubble_sort(sorted_patients)

                            st.success("Bubble Sort completed successfully!")
                            st.markdown("**Patients sorted by Age**")
                            show_table(sorted_patients)

                        except Exception as e:
                            st.error(f"Unable to sort patients: {e}")

        # Second row: Selection Sort and Merge Sort
        col3, col4 = st.columns(2, gap="large")

        # SELECTION SORT
        with col3:
            with st.container(border=True, key="sort-selection-card"):

                st.markdown(
                    """
                    <div class="sort-card-heading">
                        <div class="sort-icon">⏱</div>
                        <div>
                            <h3>Selection Sort</h3>
                            <span class="sort-tag">Waiting Time</span>
                        </div>
                    </div>
                    <p class="sort-description">
                        Places patients who have waited the longest
                        at the top of the waiting list.
                    </p>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    "Run Selection Sort",
                    key="run_selection",
                    use_container_width=True,
                    type="primary"
                ):
                    if not patients:
                        st.warning("No patient records available.")
                    else:
                        try:
                            with st.spinner("Executing Selection Sort..."):
                                sorted_patients = patients.copy()
                                selection_sort(sorted_patients)

                            st.success("Selection Sort completed successfully!")
                            st.markdown(
                                "**Waiting Patients – Longest Waiting First**"
                            )
                            show_table(sorted_patients)

                        except Exception as e:
                            st.error(f"Unable to sort patients: {e}")

        # MERGE SORT
        with col4:
            with st.container(border=True, key="sort-merge-card"):

                st.markdown(
                    """
                    <div class="sort-card-heading">
                        <div class="sort-icon">A↔Z</div>
                        <div>
                            <h3>Merge Sort</h3>
                            <span class="sort-tag">Patient Name</span>
                        </div>
                    </div>
                    <p class="sort-description">
                        Arranges patient records alphabetically
                        by name from A to Z.
                    </p>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    "Run Merge Sort",
                    key="run_merge",
                    use_container_width=True,
                    type="primary"
                ):
                    if not patients:
                        st.warning("No patient records available.")
                    else:
                        try:
                            with st.spinner("Executing Merge Sort..."):
                                sorted_patients = merge_sort(patients.copy())

                            st.success("Merge Sort completed successfully!")
                            st.markdown("**Patients sorted by Name (A–Z)**")
                            show_table(sorted_patients)

                        except Exception as e:
                            st.error(f"Unable to sort patients: {e}")

        # QUICK SORT - EMERGENCY PRIORITY
        with st.container(border=True, key="sort-quick-card"):

            st.markdown(
                """
                <div class="quick-sort-heading">
                    <div class="quick-sort-icon">🚨</div>
                    <div>
                        <h3>Quick Sort – Emergency Priority</h3>
                        <span class="quick-sort-tag">Emergency Management</span>
                    </div>
                </div>
                <p class="sort-description">
                    Prioritizes Emergency patients before Normal patients
                    to support faster emergency management.
                </p>
                <div class="priority-legend">
                    <span class="emergency-label">● Emergency Priority</span>
                    <span class="normal-label">● Normal Priority</span>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                "🚨 Run Quick Sort",
                key="run_quick",
                use_container_width=True,
                type="primary"
            ):
                if not patients:
                    st.warning("No patient records available.")
                else:
                    try:
                        with st.spinner("Executing Quick Sort..."):
                            sorted_patients = quick_sort(patients.copy())

                        st.success(
                            "Patients sorted by emergency priority!"
                        )
                        st.markdown(
                            "**Emergency Priority Patients First**"
                        )
                        show_table(sorted_patients)

                    except Exception as e:
                        st.error(f"Unable to sort patients: {e}")



# ==================================================
# QUEUE MANAGEMENT PAGE
# ==================================================

elif st.session_state.current_page == "queue":

    page_title("⏳ Queue Management")

    if st.button("⬅️ Back to Dashboard"):
        st.session_state.current_page = "dashboard"
        st.rerun()

    st.divider()

    st.subheader("Patients Waiting for Treatment")

    if len(patient_queue) == 0:

        st.info("No patients are currently waiting.")

    else:

        st.write("Waiting Queue (First In, First Out)")

        for index, patient in enumerate(
            view_queue(),
            start=1
        ):
            patient_card(patient, position=index)

    st.divider()

    st.subheader("Treat Next Patient")

    if st.button(
        "Treat Next Patient",
        use_container_width=True,
        type="primary"
    ):

        treated_patient = treat_next_patient()

        if treated_patient is not None:

            priority_value = (
                1 if treated_patient["priority"] == "Emergency"
                else 2
            )

            priority_entry = (
                priority_value,
                treated_patient
            )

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

    page_title("🚨 Emergency Patient Management")

    if st.button("⬅️ Back to Dashboard"):
        st.session_state.current_page = "dashboard"
        st.rerun()

    st.divider()

    st.subheader("Patients Ordered by Priority")

    emergency_patients = view_priority_queue()

    if emergency_patients:

        for position, patient in enumerate(
            emergency_patients,
            start=1
        ):
            patient_card(patient, position=position)

        st.divider()

        if st.button(
            "🚨 Treat Highest Priority Patient",
            use_container_width=True,
            type="primary"
        ):

            treated_patient = treat_priority_patient()

            if treated_patient is not None:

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

    # Search page heading
    st.markdown(
        """
        <div class="search-page-heading">
            <div class="search-page-icon">⌕</div>
            <div>
                <h1>Search Patient</h1>
                <p>Find patient records quickly and easily.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Back button
    if st.button("← Back to Dashboard", key="search_back"):
        st.session_state.current_page = "dashboard"
        st.rerun()

    st.write("")

    # Center the search card
    left, center, right = st.columns([1, 8, 1])

    with center:

        with st.container(border=True, key="search-card"):

            st.markdown(
                """
                <div class="search-card-heading">
                    <div class="search-card-icon">⌕</div>
                    <div>
                        <h3>Find Patient</h3>
                        <p>Enter the patient's details below to find their record.</p>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            search_value = st.text_input(
                "Patient ID or Name",
                placeholder="Enter Patient ID or Patient Name",
                key="patient_search_input",
                label_visibility="visible"
            )

            st.markdown(
                """
                <div class="search-info">
                    <span>ⓘ</span>
                    <div>
                        <b>Search tip</b>
                        <p>You can search using a Patient ID (for example, 101)
                        or a patient's name (for example, Rahul).</p>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            search_clicked = st.button(
                "⌕  Search Patient",
                key="search_patient_button",
                use_container_width=True,
                type="primary"
            )

            if search_clicked:

                if not search_value.strip():

                    st.warning(
                        "Please enter a Patient ID or Patient Name."
                    )

                else:

                    try:
                        with st.spinner("Searching patient records..."):

                            result = linear_search(
                                patients,
                                search_value.strip()
                            )

                        if result is not None:

                            st.success("Patient found successfully!")

                            st.markdown(
                                '<div class="search-result-heading">'
                                '<span>✓</span> Patient Information'
                                '</div>',
                                unsafe_allow_html=True
                            )

                            patient_card(result)

                        else:

                            st.markdown(
                                """
                                <div class="search-empty-state">
                                    <div class="search-empty-icon">⌕</div>
                                    <h3>No Patient Found</h3>
                                    <p>We couldn't find a patient matching
                                    your search. Please check the Patient ID
                                    or Name and try again.</p>
                                </div>
                                """,
                                unsafe_allow_html=True
                            )

                    except Exception:
                        st.error(
                            "Something went wrong while searching. "
                            "Please try again."
                        )



# ==================================================
# PATIENT RECORDS PAGE - BINARY SEARCH
# ==================================================



elif st.session_state.current_page == "records":

    # ==========================================
    # PATIENT RECORDS PAGE CSS
    # ==========================================

    st.markdown("""
    <style>

    .records-header {
        color: #0b3b2e;
        font-size: 30px;
        font-weight: 800;
        margin-bottom: 5px;
    }

    .records-subtitle {
        color: #718278;
        font-size: 14px;
        margin-bottom: 20px;
    }

    .records-search-heading {
        color: #0b3b2e;
        font-size: 21px;
        font-weight: 750;
        margin-bottom: 6px;
    }

    .records-search-description {
        color: #718278;
        font-size: 13px;
        margin-bottom: 18px;
    }

    .records-info {
        background: #edf7f1;
        border-left: 4px solid #16845b;
        padding: 15px 18px;
        border-radius: 10px;
        margin: 22px 0 30px;
        color: #24513d;
        font-size: 13px;
        line-height: 1.6;
    }

    .records-count {
        display: inline-flex;
        align-items: center;
        gap: 12px;
        background: #eaf6ef;
        border: 1px solid #d5eade;
        padding: 12px 20px;
        border-radius: 12px;
        margin: 10px 0 20px;
    }

    .records-count-number {
        color: #12633f;
        font-size: 24px;
        font-weight: 800;
    }

    .records-count-label {
        color: #64796d;
        font-size: 12px;
    }

    .records-table-container {
        width: 100%;
        overflow-x: auto;
        border: 1px solid #dce9e1;
        border-radius: 13px;
        background: white;
    }

    .records-table {
        width: 100%;
        min-width: 850px;
        border-collapse: collapse;
    }

    .records-table th {
        background: #12633f;
        color: white;
        padding: 15px;
        text-align: left;
        font-size: 13px;
        white-space: nowrap;
    }

    .records-table td {
        padding: 14px 15px;
        color: #294438;
        border-bottom: 1px solid #edf1ee;
        font-size: 13px;
    }

    .records-table tbody tr:nth-child(even) {
        background: #f5faf7;
    }

    .records-table tbody tr:hover {
        background: #e8f5ef;
    }

    .priority-badge {
        display: inline-block;
        padding: 5px 11px;
        border-radius: 20px;
        font-size: 11px;
        font-weight: 700;
        white-space: nowrap;
    }

    .priority-normal {
        background: #e1f4e8;
        color: #147344;
    }

    .priority-medium {
        background: #fff0d6;
        color: #a96308;
    }

    .priority-emergency {
        background: #ffe5e5;
        color: #bd3030;
    }

    .records-empty {
        text-align: center;
        padding: 40px 20px;
        border: 1px dashed #c9ddd0;
        background: white;
        border-radius: 15px;
    }

    .records-empty h3 {
        color: #0b3b2e;
    }

    .records-empty p {
        color: #718278;
        font-size: 13px;
    }

    @media (max-width: 600px) {
        .records-header {
            font-size: 25px;
        }

        .records-table-container {
            border-radius: 10px;
        }
    }
                


    /* Search Patient Record Button */

.st-key-records_search_button button {
    background: #16845b !important;
    color: #ffffff !important;
    border: 1px solid #16845b !important;
    border-radius: 10px !important;
    padding: 10px 18px !important;
    min-height: 43px !important;
    font-size: 14px !important;
    font-weight: 700 !important;
    transition: all 0.2s ease !important;
}

/* Hover Effect */

.st-key-records_search_button button:hover {
    background: #0f6b49 !important;
    border-color: #0f6b49 !important;
    transform: translateY(-2px);
    box-shadow: 0 5px 12px rgba(22, 132, 91, 0.20);
}

/* Click Effect */

.st-key-records_search_button button:active {
    transform: translateY(0);
    box-shadow: none;
}
    </style>
    """, unsafe_allow_html=True)

    # ==========================================
    # PAGE HEADING
    # ==========================================

    st.markdown(
        '<div class="records-header">📋 Patient Records</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="records-subtitle">'
        'Manage, search, and review all registered patients.'
        '</div>',
        unsafe_allow_html=True
    )

    # Back to Dashboard
    # Uses the same standard Streamlit button as Search Patient.
    if st.button("← Back to Dashboard", key="search_back"):
        st.session_state.current_page = "dashboard"
        st.rerun()

    st.divider()

    # ==========================================
    # BINARY SEARCH SECTION
    # ==========================================

    with st.container(border=True):

        st.markdown(
            """
            <div class="records-search-heading">
                🔎 Search Patient by ID
            </div>

            <div class="records-search-description">
                Find an existing patient record quickly using
                the Binary Search algorithm and unique Patient ID.
            </div>
            """,
            unsafe_allow_html=True
        )

        col1, col2 = st.columns([3, 1])

        with col1:

            patient_id = st.number_input(
                "🔍 Enter Patient ID",
                min_value=1,
                step=1,
                key="records_patient_id",
                help="Enter the unique ID assigned to the patient."
            )

        with col2:

            st.write("")

            search_clicked = st.button(
                "Search Patient Record",
                use_container_width=True,
                type="primary",
                key="records_search_button"
            )

        if search_clicked:

            result = binary_search(patients, patient_id)

            if result is not None:

                st.success("✅ Patient record found successfully!")

                patient_card(result)

            else:

                st.error(
                    f"Patient record not found for ID {patient_id}."
                )

    # ==========================================
    # BINARY SEARCH INFORMATION
    # ==========================================

    st.markdown(
        """
        <div class="records-info">
            <strong>ⓘ About Binary Search</strong><br>
            Binary Search locates a patient using their Patient ID.
            It repeatedly divides the sorted search range into halves,
            making the searching process efficient.
        </div>
        """,
        unsafe_allow_html=True
    )

    # ==========================================
    # ALL REGISTERED PATIENTS
    # ==========================================

    st.subheader("👥 All Registered Patients")

    st.markdown(
        f"""
        <div class="records-count">
            <div style="font-size:25px;">👥</div>
            <div>
                <div class="records-count-number">
                    {len(patients)}
                </div>
                <div class="records-count-label">
                    Total Registered Patients
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if patients:

        import html

        headers = [
            "Patient ID",
            "Patient Name",
            "Age",
            "Gender",
            "Phone",
            "Disease",
            "Priority"
        ]

        table_html = """
        <div class="records-table-container">
        <table class="records-table">
        <thead><tr>
        """

        for header in headers:
            table_html += f"<th>{header}</th>"

        table_html += "</tr></thead><tbody>"

        for patient in patients:

            priority = str(patient.get("priority", "Normal"))

            priority_class = {
                "Normal": "priority-normal",
                "Medium": "priority-medium",
                "Emergency": "priority-emergency"
            }.get(priority, "priority-normal")

            table_html += "<tr>"

            values = [
                patient.get("id", "—"),
                patient.get("name", "—"),
                patient.get("age", "—"),
                patient.get("gender", "—"),
                patient.get("phone", "—"),
                patient.get("disease", "—")
            ]

            for value in values:

                table_html += (
                    f"<td>{html.escape(str(value))}</td>"
                )

            table_html += (
                f'<td><span class="priority-badge {priority_class}">'
                f'{html.escape(priority)}</span></td>'
            )

            table_html += "</tr>"

        table_html += "</tbody></table></div>"

        st.markdown(
            table_html,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            """
            <div class="records-empty">
                <div style="font-size:40px;">📋</div>
                <h3>No Patient Records Yet</h3>
                <p>
                    Registered patient information will appear here.
                    Start by registering a new patient.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )



# ==================================================
# DASHBOARD PAGE
# ==================================================

else:

    dashboard_hero(
        len(patients),
        len(patient_queue),
        sum(
            1 for p in patient_queue
            if p["priority"] == "Emergency"
        )
    )

    # Dashboard statistics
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

    modules = [
        (
            "👤",
            "Patient Registration",
            "registration",
            "Register patients and undo the last entry."
        ),
        (
            "🔍",
            "Search Patient",
            "search",
            "Find a patient by ID or name."
        ),
        (
            "📋",
            "Patient Records",
            "records",
            "Look up a record and view every patient."
        ),
        (
            "🚨",
            "Emergency Management",
            "emergency",
            "Treat patients in priority order."
        ),
        (
            "⏳",
            "Queue Management",
            "queue",
            "Manage the first-in, first-out waiting line."
        ),
        (
            "🔢",
            "Sorting Algorithms",
            "sorting",
            "Sort patient data with five algorithms."
        )
    ]

    for row in (modules[:3], modules[3:]):

        columns = st.columns(3)

        for column, (icon, name, page, description) in zip(
            columns,
            row
        ):

            with column:

                module_card(icon, name, description)

                if st.button(
                    "Open",
                    key="open_" + page,
                    use_container_width=True
                ):
                    st.session_state.current_page = page
                    st.rerun()
