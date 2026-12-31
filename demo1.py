import streamlit as st
import time
import matplotlib.pyplot as plt
# st.title("Details")

# fn=st.text_input("Enter your name:")
# mn=st.text_input("Enter father name:")
# ln=st.text_input("Enter Last name:")

# height=st.number_input("Enter Height:",4.0,6.0,step=0.1)

# dob=st.date_input("Enter dob:")

# time=st.time_input("Enter birth time:")

# city=st.selectbox("City",["Ahmedabad","Mumbai","Delhi","Kolkata"])

# hobbies=st.multiselect("Hobbies",["Travelling","Singing","Reading","Sports"])

# gender=st.radio("Gender",["Male","Female"])

# add=st.text_area("Addres:")

# exp=st.text_area("Expectation")

# if st.button("Submit"):
#     st.write("Name : ",fn+mn+ln)
#     st.write("Height : ",height)
#     st.write("DOB : ",dob)
#     st.write("Time : ",time)
#     st.write("City : ",city)
#     st.write("Hobbies : ",hobbies)
#     st.write("Gender : ",gender)
#     st.write("address : ",add)
#     st.write("Expectation : ",exp)










# sub=st.sidebar.selectbox("Subject",["Python","FSD","DE"])
# if(sub=="Python"):
#     t=st.text_input("Enter Title:")
#     n=st.text_input("Enter Name:")
#     c=st.selectbox("Case",["1","2","3"])
#     m=st.number_input("Enter Marks:")
#     if st.button("Submit"):
#         st.write("Title:",t)
#         st.write("Name:",n)
#         st.write("Case:",c)
#         if(c=="1"):
#             st.write("Marks",m)
#         if(c=="2"):
#             st.write("Marks",m+m*0.10)
#         if(c=="3"):
#             st.write("Marks",m+m*0.20)

# if(sub=="FSD"):
#     t=st.text_input("Enter Title:")
#     n=st.text_input("Enter Name:")
#     c=st.selectbox("Case",["1","2","3"])
#     if st.button("Submit"):
#         st.write("Title:",t)
#         st.write("Name:",n)
#         st.write("Case:",c)

# if(sub=="DE"):
#     t=st.text_input("Enter Title:")
#     n=st.text_input("Enter Name:")
#     c=st.selectbox("Case",["1","2","3"])
#     if st.button("Submit"):
#         st.write("Title:",t)
#         st.write("Name:",n)
#         st.write("Case:",c)













# m1=st.number_input("Enter marks 1:")
# m2=st.number_input("Enter marks 2:")
# m3=st.number_input("Enter marks 3:")
# m4=st.number_input("Enter marks 4:")
# m5=st.number_input("Enter marks 5:")

# if st.button("Calculate"):
#     total=m1+m2+m3+m4+m5
#     st.write("Total Marks",total)
#     avg=total/5
#     st.write("Avg Marks",avg)

#     if(avg>80):
#         st.write("First")
#     if(avg>60 and avg<80):
#         st.write("Second")
#     if(avg<60):
#         st.write("Fail")





# if st.button("frrr"):
#     st.snow()








# c1,c2,c3=st.columns(3)

# with c1:
#     st.header("PYTHON")
#     n=st.text_input("Enter Title python:")
#     m=st.text_input("Enter marks python")
#     if st.button("submit1"):
#         with st.expander("show"):
#             st.write("Title:",n)
#             st.write("Marks:",m)

# with c2:
#     st.header("FSD")
#     n=st.text_input("Enter Title fsd:")
#     m=st.text_input("Enter marks fsd")
#     if st.button("submit2"):
#         with st.expander("show"):
#             st.write("Title:",n)
#             st.write("Marks:",m)

# with c3:
#     st.header("DE")
#     n=st.text_input("Enter Title de:")
#     m=st.text_input("Enter marks de")
#     if st.button("submit3"):
#         with st.expander("show"):
#             st.write("Title:",n)
#             st.write("Marks:",m)










# m=70
# p=st.progress(0)
# for i in range(m):
#     time.sleep(0.1)
#     p.progress(i+1)






# if st.button("click karo"):
#     with st.spinner("wait..."):
#         time.sleep(5)









# x=["A","B","C","D"]
# y=[10,20,30,40]
# plt.plot(x,y)
# st.pyplot(plt)






# y=[10,20,30,40]
# st.line_chart(y)