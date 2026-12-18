from sklearn.impute import SimpleImputer
import pandas as pd
import streamlit as st
import pickle

import pickle, joblib

impute = joblib.load('meanimpute')
winsor = joblib.load('winzor')
poly_model = pickle.load(open('poly_model.pkl', 'rb'))
impute = pickle.load(open("meanimpute", "rb"))

def predict_AT(data):
    clean1 = pd.DataFrame(
        impute.transform(data),
        columns=data.select_dtypes(exclude=['object']).columns
    )
    clean2 = pd.DataFrame(
        winsor.transform(clean1),
        columns=clean1.columns
    )
    prediction = pd.DataFrame(
        poly_model.predict(clean2),
        columns=['Pred_AT']
    )
    final = pd.concat([prediction, data], axis=1)
    return final

def main():
    st.title("AT prediction")
    st.sidebar.title("AT Prediction")

    html_temp = """
    <div style="background-color:tomato;padding:10px">
    <h2 style="color:white;text-align:center;">AT prediction ML App </h2>
    </div>
    """
    st.markdown(html_temp, unsafe_allow_html=True)

    uploadedFile = st.sidebar.file_uploader("Choose a file", type=['csv', 'xlsx'], accept_multiple_files=False, key="fileUploader")

    data = None
    if uploadedFile is not None:
        try:
            data = pd.read_csv(uploadedFile)
        except:
            try:
                data = pd.read_excel(uploadedFile)
            except:
                data = pd.DataFrame()
    else:
        st.sidebar.warning("You need to upload a CSV or an Excel file.")

    if st.button("Predict"):
        if data is None or data.empty:
            st.warning("Pehle CSV ya Excel file upload karo.")
        else:
            result = predict_AT(data)
            import seaborn as sns
            cm = sns.light_palette("blue", as_cmap=True)
            st.table(result.style.background_gradient(cmap=cm))

if _name_ == '_main_':
    main()

    
