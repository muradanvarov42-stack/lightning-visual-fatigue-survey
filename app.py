# =============================================================================
# Lighting Conditions and Visual Fatigue During Reading Survey
# Module: Fundamentals of Programming, 4BUIS008C (Level 4)
# This program conducts a psychological state survey about lighting
# conditions and visual fatigue experienced during academic reading.
# Interface: Web-based (Streamlit)
# =============================================================================

import streamlit as st       # Web framework for the survey interface
import json                  # For saving/loading results in JSON format
import csv                   # For saving results in CSV format
import os                    # For file path operations
import io                    # For in-memory file handling
from datetime import datetime  # For date of birth validation

# ========================== VARIABLE TYPES USED =============================
# The following 10 variable types are demonstrated in this program:
# 1. int       — scores, indices, total_score
# 2. str       — names, questions, file content
# 3. float     — version number (version_float)
# 4. list      — questions list, answers list, errors list
# 5. tuple     — score ranges for psychological states
# 6. range     — used in for-loop iteration
# 7. bool      — validation flags (is_valid, name_ok)
# 8. dict      — question dictionaries, result records
# 9. set       — allowed characters for name validation
# 10. frozenset — immutable set of valid file extensions
# ============================================================================

# ---------------- GLOBAL CONSTANTS (variable types demonstrated) ------------

# float: version of the program
version_float = 1.0

# frozenset: immutable set of valid file extensions for loading results
VALID_EXTENSIONS = frozenset({".json", ".csv", ".txt"})

# set: allowed characters for name validation
ALLOWED_NAME_CHARS = set(
    "abcdefghijklmnopqrstuvwxyz"
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    " -'"
)

# dict: psychological states mapped to tuple score ranges
# tuple: each value is a tuple of (min_score, max_score)
psych_states = {
    "Optimal Visual Comfort": (0, 14),
    "Minimal Fatigue": (15, 28),
    "Mild Visual Fatigue": (29, 42),
    "Moderate Visual Fatigue": (43, 56),
    "High Visual Fatigue": (57, 70),
    "Severe Visual Fatigue": (71, 85),
    "Critical Visual Fatigue": (86, 100)
}

# dict: descriptions for each psychological state
state_descriptions = {
    "Optimal Visual Comfort": "Minimal visual fatigue detected. Your lighting setup is excellent and no changes are needed.",
    "Minimal Fatigue": "Very slight visual discomfort. Minor adjustments to your reading environment may be helpful.",
    "Mild Visual Fatigue": "Noticeable eye strain present. Consider reviewing and improving your lighting setup.",
    "Moderate Visual Fatigue": "Significant visual fatigue detected. Improving lighting conditions is strongly advised.",
    "High Visual Fatigue": "Elevated visual fatigue levels. Significant changes to your reading environment are recommended.",
    "Severe Visual Fatigue": "Serious visual fatigue present. A professional eye examination is advised alongside lighting improvements.",
    "Critical Visual Fatigue": "Extremely high visual fatigue. Urgent intervention for both lighting conditions and eye care is needed."
}


# ======================== USER-DEFINED FUNCTIONS ============================

def load_questions_from_file(filepath: str) -> list:
    """
    Loads survey questions from an external JSON file.
    Returns a list of question dictionaries.
    Uses: file I/O, JSON parsing, list, dict
    """
    # Read the JSON file containing all 25 questions
    with open(filepath, "r", encoding="utf-8") as f:
        raw_questions = json.load(f)  # list of dicts

    # Convert inner lists to tuples for answer options
    # list: questions_loaded stores all question dicts
    questions_loaded = []  # list
    for item in raw_questions:
        question_dict = {  # dict
            "q": str(item["q"]),  # str
            "opts": [tuple(opt) for opt in item["opts"]]  # tuple inside list
        }
        questions_loaded.append(question_dict)

    return questions_loaded


def validate_name(name: str) -> bool:
    """
    Validates that a name contains only allowed characters:
    letters (a-z, A-Z), hyphens (-), apostrophes ('), and spaces.
    No digits or other punctuation allowed.
    Covers names like O'Connor, Smith-Jones, Mary Ann.
    Uses: for loop, set, bool, str
    """
    # bool: flag to track validation result
    is_valid = True  # bool

    # Check if name is empty after stripping whitespace
    if len(name.strip()) == 0:
        is_valid = False
        return is_valid

    # for loop: iterate through each character for validation
    for char in name:
        if char not in ALLOWED_NAME_CHARS:  # set membership check
            is_valid = False  # bool
            return is_valid

    # Ensure name is not only spaces, hyphens, or apostrophes
    has_letter = False  # bool
    for char in name:
        if char.isalpha():
            has_letter = True
            break

    return has_letter


def validate_student_id(sid: str) -> bool:
    """
    Validates that a student ID contains only digits.
    Uses: while loop for character-by-character validation
    """
    # Check if empty
    if len(sid.strip()) == 0:
        return False

    # while loop: iterate through each character for input validation
    i = 0  # int: loop counter
    while i < len(sid):
        if not sid[i].isdigit():
            return False  # bool
        i += 1  # int increment

    return True  # bool


def validate_dob(dob_str: str) -> bool:
    """
    Validates the date of birth format (YYYY-MM-DD) and checks
    that the date values are correct (e.g., no month 13).
    Uses: conditional statements (if, elif, else), str, bool
    """
    # Try to parse the date string
    try:
        parsed_date = datetime.strptime(dob_str, "%Y-%m-%d")

        # Conditional statements: validate date is reasonable
        current_year = int(datetime.now().year)  # int
        birth_year = int(parsed_date.year)  # int

        # if-elif-else: check if date is within a reasonable range
        if birth_year > current_year:
            return False  # Future date not allowed
        elif birth_year < 1900:
            return False  # Too far in the past
        else:
            return True  # Date is valid
    except ValueError:
        return False


def interpret_score(score: int) -> str:
    """
    Determines the psychological state based on total score.
    Uses: for loop, dict, tuple, if conditional, str
    """
    # Iterate through psychological states to find matching range
    for state, score_range in psych_states.items():
        # tuple unpacking: get min and max from the range tuple
        min_score, max_score = score_range  # tuple

        # if conditional: check if score falls within this range
        if min_score <= score <= max_score:
            return str(state)  # str

    return "Unknown"


def get_state_description(state: str) -> str:
    """
    Returns a detailed description for a given psychological state.
    Uses: dict lookup, str
    """
    return state_descriptions.get(state, "No description available.")


def format_results_as_txt(record: dict) -> str:
    """
    Formats the survey results as a plain text string.
    Uses: str concatenation, for loop, range, dict
    """
    # str: build the text output
    txt_output = "=" * 60 + "\n"
    txt_output += "LIGHTING CONDITIONS AND VISUAL FATIGUE SURVEY RESULTS\n"
    txt_output += "=" * 60 + "\n\n"
    txt_output += f"Name: {record['surname']} {record['name']}\n"
    txt_output += f"Date of Birth: {record['dob']}\n"
    txt_output += f"Student ID: {record['student_id']}\n"
    txt_output += f"Date Taken: {record['date_taken']}\n"
    txt_output += f"Program Version: {record['version']}\n\n"
    txt_output += "-" * 60 + "\n"
    txt_output += "ANSWERS:\n"
    txt_output += "-" * 60 + "\n\n"

    # range: iterate through answers using index
    for i in range(len(record["answers"])):  # range
        answer = record["answers"][i]  # dict
        txt_output += f"Q{i + 1}. {answer['question']}\n"
        txt_output += f"   Answer: {answer['selected_option']} "
        txt_output += f"(Score: {answer['score']})\n\n"

    txt_output += "-" * 60 + "\n"
    txt_output += f"TOTAL SCORE: {record['total_score']}\n"
    txt_output += f"RESULT: {record['result']}\n"
    txt_output += f"DESCRIPTION: {record['description']}\n"
    txt_output += "=" * 60 + "\n"

    return txt_output


def format_results_as_csv(record: dict) -> str:
    """
    Formats the survey results as a CSV string.
    Uses: csv module, io module, list, dict
    """
    output = io.StringIO()
    writer = csv.writer(output)

    # Write header information
    writer.writerow(["Field", "Value"])
    writer.writerow(["Surname", record["surname"]])
    writer.writerow(["Given Name", record["name"]])
    writer.writerow(["Date of Birth", record["dob"]])
    writer.writerow(["Student ID", record["student_id"]])
    writer.writerow(["Date Taken", record["date_taken"]])
    writer.writerow(["Version", record["version"]])
    writer.writerow(["Total Score", record["total_score"]])
    writer.writerow(["Result", record["result"]])
    writer.writerow(["Description", record["description"]])
    writer.writerow([])

    # Write answers
    writer.writerow(["Question Number", "Question", "Selected Option", "Score"])
    for i in range(len(record["answers"])):  # range
        ans = record["answers"][i]
        writer.writerow([i + 1, ans["question"], ans["selected_option"], ans["score"]])

    return output.getvalue()


def display_loaded_results(data: dict):
    """
    Displays previously saved survey results on screen.
    Uses: dict, str, list, conditional statements
    """
    st.subheader("Loaded Survey Results")

    # Display personal information
    if "surname" in data and "name" in data:
        st.write(f"**Name:** {data['surname']} {data['name']}")
    if "dob" in data:
        st.write(f"**Date of Birth:** {data['dob']}")
    if "student_id" in data:
        st.write(f"**Student ID:** {data['student_id']}")
    if "date_taken" in data:
        st.write(f"**Date Taken:** {data['date_taken']}")

    # Display result
    if "total_score" in data:
        st.write(f"**Total Score:** {data['total_score']}")
    if "result" in data:
        st.markdown(f"### Result: {data['result']}")
    if "description" in data:
        st.info(data["description"])

    # Display individual answers if available
    if "answers" in data:
        st.subheader("Individual Answers")
        for i, ans in enumerate(data["answers"]):
            st.write(f"**Q{i + 1}.** {ans.get('question', 'N/A')}")
            st.write(f"   Answer: {ans.get('selected_option', 'N/A')} "
                     f"(Score: {ans.get('score', 'N/A')})")


def parse_uploaded_file(uploaded_file) -> dict:
    """
    Parses an uploaded file (JSON, CSV, or TXT) and returns a dict.
    Uses: conditional (if-elif-else), str, frozenset, dict
    """
    filename = str(uploaded_file.name)  # str
    content = uploaded_file.read().decode("utf-8")  # str

    # Get file extension and validate against frozenset
    _, ext = os.path.splitext(filename)
    ext = ext.lower()

    # if-elif-else: handle different file formats
    if ext not in VALID_EXTENSIONS:  # frozenset check
        st.error("Unsupported file format. Please upload a JSON, CSV, or TXT file.")
        return {}

    if ext == ".json":
        try:
            data = json.loads(content)  # dict
            return data
        except json.JSONDecodeError:
            st.error("Invalid JSON file. Please check the file format.")
            return {}
    elif ext == ".csv":
        # Parse CSV back into a dictionary
        reader = csv.reader(io.StringIO(content))
        rows = list(reader)  # list
        data = {}
        answers = []
        reading_answers = False  # bool

        for row in rows:
            if len(row) == 0:
                continue
            if row[0] == "Question Number":
                reading_answers = True
                continue
            if reading_answers and len(row) >= 4:
                answers.append({
                    "question": row[1],
                    "selected_option": row[2],
                    "score": int(row[3])
                })
            elif not reading_answers and len(row) >= 2:
                key = row[0].lower().replace(" ", "_")
                data[key] = row[1]

        if answers:
            data["answers"] = answers
        return data
    else:
        # TXT format — display raw content
        st.text(content)
        return {"raw_text": content}


# ======================== STREAMLIT APP =====================================

# Configure the page
st.set_page_config(
    page_title="Lighting & Visual Fatigue Survey",
    page_icon="💡",
    layout="centered"
)

# App title and description
st.title("💡 Lighting Conditions and Visual Fatigue During Reading Survey")
st.markdown(
    "This survey explores how lighting preferences and conditions "
    "affect visual fatigue during academic reading. "
    "Please answer all questions honestly."
)

st.divider()

# -------------------- MODE SELECTION --------------------
# On program start, prompt user to choose an action
mode = st.radio(
    "What would you like to do?",
    options=["Start a new questionnaire", "Load existing results from a file"],
    index=0,
    key="mode_select"
)

st.divider()

# ==================== MODE 1: LOAD EXISTING RESULTS =====================
if mode == "Load existing results from a file":
    st.subheader("📂 Load Previous Results")
    st.write("Upload a previously saved result file (JSON, CSV, or TXT).")

    uploaded_file = st.file_uploader(
        "Choose a file",
        type=["json", "csv", "txt"],
        key="file_uploader"
    )

    if uploaded_file is not None:
        loaded_data = parse_uploaded_file(uploaded_file)
        if loaded_data and "raw_text" not in loaded_data:
            display_loaded_results(loaded_data)
        elif not loaded_data:
            st.warning("Could not parse the uploaded file.")

# ==================== MODE 2: NEW QUESTIONNAIRE =========================
else:
    st.subheader("📝 Personal Information")

    # --- User Info Input ---
    col1, col2 = st.columns(2)
    with col1:
        surname = st.text_input("Surname", key="surname_input")
    with col2:
        name = st.text_input("Given Name", key="name_input")

    dob = st.text_input(
        "Date of Birth (YYYY-MM-DD)",
        placeholder="e.g., 2005-03-15",
        key="dob_input"
    )
    sid = st.text_input(
        "Student ID (digits only)",
        placeholder="e.g., 00012345",
        key="sid_input"
    )

    st.divider()

    # --- Load Questions from External File ---
    # list: store all questions loaded from JSON file
    questions = load_questions_from_file("questions.json")

    # int: total number of questions
    total_questions = int(len(questions))  # int
    st.write(f"**Total questions:** {total_questions}")

    st.subheader("📋 Survey Questions")
    st.info("Please answer all 25 questions below, then click Submit.")

    # --- Display All Questions ---
    # list: store user responses
    user_responses = []  # list

    for idx in range(total_questions):  # range
        q = questions[idx]  # dict
        # list: extract option labels
        opt_labels = [str(opt[0]) for opt in q["opts"]]  # list of str
        choice = st.selectbox(
            f"Q{idx + 1}. {q['q']}",
            options=opt_labels,
            key=f"question_{idx}"
        )
        user_responses.append((idx, choice))  # tuple stored in list

    st.divider()

    # --- File Format Selection ---
    st.subheader("💾 Save Options")
    save_format = st.selectbox(
        "Choose file format for saving your results:",
        options=["JSON", "CSV", "TXT"],
        index=0,
        key="format_select"
    )

    # --- Submit Button ---
    if st.button("✅ Submit Survey", type="primary", key="submit_btn"):

        # ---- INPUT VALIDATION ----
        # list: collect validation errors
        errors = []  # list

        # Validate surname using for-loop based function
        name_ok = validate_name(surname)  # bool
        if not name_ok:
            errors.append("Invalid surname. Use only letters, hyphens, apostrophes, and spaces.")

        # Validate given name
        if not validate_name(name):
            errors.append("Invalid given name. Use only letters, hyphens, apostrophes, and spaces.")

        # Validate date of birth
        dob_valid = validate_dob(dob)  # bool
        if not dob_valid:
            errors.append("Invalid date of birth. Use format YYYY-MM-DD with a valid date.")

        # Validate student ID using while-loop based function
        sid_valid = validate_student_id(sid)  # bool
        if not sid_valid:
            errors.append("Invalid Student ID. Enter digits only.")

        # --- Display Errors or Process Results ---
        if len(errors) > 0:
            for error_msg in errors:
                st.error(error_msg)
        else:
            st.success("All inputs validated successfully!")

            # ---- CALCULATE SCORE ----
            # int: accumulate total score
            total_score = int(0)  # int
            # list: store detailed answers
            answers = []  # list

            for idx, choice in user_responses:
                q = questions[idx]  # dict
                # Find the score for the selected option
                score = int(0)  # int
                for label, pts in q["opts"]:  # tuple unpacking
                    if label == choice:
                        score = int(pts)  # int
                        break

                total_score += score  # int

                answers.append({  # dict inside list
                    "question": str(q["q"]),  # str
                    "selected_option": str(choice),  # str
                    "score": score  # int
                })

            # ---- DETERMINE RESULT ----
            # str: get psychological state
            status = interpret_score(total_score)
            # str: get description
            description = get_state_description(status)

            # ---- DISPLAY RESULTS ----
            st.divider()
            st.subheader("📊 Your Results")
            st.markdown(f"### Result: {status}")
            st.markdown(f"**Total Score:** {total_score} out of {total_questions * 4}")
            st.info(f"**Description:** {description}")

            # ---- BUILD RESULT RECORD ----
            # dict: complete result record
            record = {
                "surname": str(surname),  # str
                "name": str(name),  # str
                "dob": str(dob),  # str
                "student_id": str(sid),  # str
                "date_taken": str(datetime.now().strftime("%Y-%m-%d %H:%M:%S")),  # str
                "total_score": total_score,  # int
                "max_possible_score": int(total_questions * 4),  # int
                "result": status,  # str
                "description": description,  # str
                "answers": answers,  # list
                "version": version_float  # float
            }

            # ---- SAVE AND DOWNLOAD ----
            # Conditional: choose format based on user selection
            if save_format == "JSON":
                # JSON format (10 pts)
                file_content = json.dumps(record, indent=2)
                file_name = f"{sid}_result.json"
                mime_type = "application/json"

            elif save_format == "CSV":
                # CSV format
                file_content = format_results_as_csv(record)
                file_name = f"{sid}_result.csv"
                mime_type = "text/csv"

            else:
                # TXT format
                file_content = format_results_as_txt(record)
                file_name = f"{sid}_result.txt"
                mime_type = "text/plain"

            st.divider()
            st.success(f"Your results are ready to download as {file_name}")

            # Download button
            st.download_button(
                label=f"📥 Download Results ({save_format})",
                data=file_content,
                file_name=file_name,
                mime=mime_type,
                key="download_btn"
            )

# ======================== FOOTER ============================================
st.divider()
st.caption(
    f"Lighting Conditions and Visual Fatigue During Reading Survey | "
    f"Version {version_float} | "
    f"Fundamentals of Programming, 4BUIS008C"
)
