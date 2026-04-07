import streamlit as st
st.title("BMI calculator")

weight = st.number_input("enter your weight en kg")
status = st.radio("select your weight format:",('cms','feet','meters'))

try:
    if status == 'meters' :
       height = st.number_input('meters')
       bmi = weight/((height)**2)
    elif status == 'feet':
        height = st.number_input('feet')
        bmi = weight/((height)**2)
    elif status == 'cms':
        height = st.number_input('cms')
        bmi = weight/((height)**2)   
except:    
    print('zero division error')
if(st.button('calculate BMI')):
    st.write(f"your BMI index is `{bmi:.2F}")

    if(bmi<18.5):
        st.warning('you are under weight')
    elif (bmi>=18.5 and bmi<24.9):
        st.success('you are healthy')
    elif (bmi>=24.9 and bmi < 29.9):
        st.error('you are overweight')
    elif (bmi>30):
        st.warning('you are extremtly over weight')    