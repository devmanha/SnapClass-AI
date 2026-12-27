import streamlit as st
import pandas as pd
from datetime import datetime
from src.database.config import supabase
from src.pipelines.voice_pipelines import process_bulk_audio


@st.dialog("Voice Attendance")
def voice_attendance_dialog(selected_subject_id):
    st.write("Record classroom audio to mark attendance.")

    audio_value = st.audio_input("Record voice")

    if audio_value is not None:
        if st.button("Run Voice Analysis", use_container_width=True, type="primary", icon=":material/mic:"):
            with st.spinner("Analyzing voice..."):

                enrolled_res = (
                    supabase.table('subject_students')
                    .select("*, students(*)")
                    .eq('subject_id', selected_subject_id)
                    .execute()
                )
                enrolled_students = enrolled_res.data

                if not enrolled_students:
                    st.warning('No students enrolled in this course')
                    st.stop()

                candidates_dict = {
                    node['students']['student_id']: node['students'].get('voice_embedding')
                    for node in enrolled_students
                }

                audio_bytes = audio_value.read()
                detected = process_bulk_audio(audio_bytes, candidates_dict)

            if not detected:
                st.warning("No matching student found.")
            else:
                current_timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
                results, attendance_to_log = [], []

                for node in enrolled_students:
                    student = node['students']
                    is_present = student['student_id'] in detected.keys()

                    results.append({
                        "Name": student['name'],
                        "ID": student['student_id'],
                        "Status": "✅ Present" if is_present else "❌ Absent"
                    })

                    attendance_to_log.append({
                        'student_id': student['student_id'],
                        'subject_id': selected_subject_id,
                        'timestamp': current_timestamp,
                        'is_present': bool(is_present)
                    })

                st.session_state.pending_attendance_result = (pd.DataFrame(results), attendance_to_log)
                st.rerun()

    if st.button("Cancel", width="stretch"):
        st.rerun()