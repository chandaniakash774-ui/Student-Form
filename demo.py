import pandas as pd
import streamlit as st

import pandas as pd
import streamlit as st 

st.set_page_config("std-form",layout="centered")
 
st.title("Student Form")

st.write("Write your name and marks")

with st.form("marks_form"):
    name = st.text_input("student name",value="")
    python = st.number_input("Entre python marks (out of 100)",min_value=0,max_value=100)
    C = st.number_input("Entre C marks (out of 100)",min_value=0,max_value=100)
    java = st.number_input("Entre java marks (out of 100)",min_value=0,max_value=100)
    submit=st.form_submit_button("submit")
marks=[python, C, java]
def std_percentage(marks):
    return round(sum(marks)/len(marks * 100)*100,2)

def std_grade(pct):
    if pct >= 80:
        return "A1"
    if pct >= 70:
        return" A"
    if pct >= 60:
        return "B"
    if pct >= 50:
        return "C"
    else:
        return "F"
    
df = pd.DataFrame({"subject": ["python", "C", "java"], "marks":marks})
    
if submit:
    marks=[python, C, java]
    pct = std_percentage(marks)
    grade = std_grade(pct)
    st.subheader(name)
    st.table(df)
    st.write(f"your percentage is {pct}")
    st.write(f"your grade is {grade}")