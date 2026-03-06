import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st
import turtle
Sety=pd.read_csv ("vgsales.csv")
Sety=Sety.dropna ()
Sety=Sety.drop_duplicates ()
st.title ("Platform and Global Sales")
st.sidebar.title ("Controls")
IceCream=st.sidebar.selectbox ("Select your platform.",Sety["Platform"].unique())
Kentucky,Clothy=st.sidebar.slider ("Select your year.",
                              int(Sety["Year"].min ()),
                              int(Sety["Year"].max()),
                              (int (Sety["Year"].min()),int (Sety["Year"].max ())))
Vimto,KinderJoy=st.sidebar.slider ("Select your global sales.",
                              int(Sety["Global_Sales"].min ()),
                              int(Sety["Global_Sales"].max()),
                              (int (Sety["Global_Sales"].min()),int (Sety["Global_Sales"].max ())))
HotnSpicy=Sety[(Sety["Platform"]==IceCream)&(Sety["Year"]>=Kentucky)&(Sety["Year"]<=Clothy)&
               (Sety["Global_Sales"]>=Vimto)&(Sety["Global_Sales"]<=KinderJoy)]
st.dataframe (HotnSpicy)
Column1,Column2,Column3=st.columns(3)
Column1.metric("Number of publishers.",HotnSpicy["Publisher"].shape[0])
Column2.metric ("Highest number of global sales.",HotnSpicy["Global_Sales"].max())
Column3.metric ("Total number of games.",HotnSpicy["Name"].nunique())
Column4,Column5,Column6=st.columns(3)
with Column4:
    plt.figure ()
    plt.hist(HotnSpicy["NA_Sales"],bins=4,alpha=0.5)
    plt.xlabel ("NA Sales")
    plt.ylabel("Count")
    plt.title ("NA Sales of vg sales.")
    st.pyplot (plt)
with Column5:
    plt.figure ()
    plt.scatter (HotnSpicy["JP_Sales"],HotnSpicy["Global_Sales"])
    plt.xlabel("JP Sales")
    plt.ylabel ("Global Sales")
    plt.title ("JP Sales and Global Sales")
    st.pyplot(plt)
with Column6:
    Kinderini=HotnSpicy.sort_values(by="Global_Sales",ascending=False).head(10)
    plt.figure ()
    plt.bar(Kinderini["Name"],Kinderini["Global_Sales"])
    plt.xlabel("Name")
    plt.ylabel ("Global Sales")
    plt.title("Name and Global Sales")
    st.pyplot(plt)
Column7,Column8,Column9=st.columns(3)
Exhibition=HotnSpicy["EU_Sales"].value_counts().head(5)
with Column7:
    plt.figure ()
    plt.pie (Exhibition,labels=Exhibition.index,autopct="%1.1f%%")
    st.pyplot(plt)
with Column8:
    plt.figure ()
    sns.countplot (x="Publisher",data=HotnSpicy)
    plt.xlabel ("Publishers")
    plt.ylabel ("Count")
    st.pyplot (plt)
with Column9:
    plt.figure()
    plt.plot(HotnSpicy["Genre"],HotnSpicy["Other_Sales"])
    plt.xlabel("Genre")
    plt.ylabel("Other Sales")
    st.pyplot(plt)