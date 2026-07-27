import streamlit as st
import time
import pandas as pd

st.set_page_config(page_title="OSI Virtual Lab", page_icon="🌐", layout="wide")

st.title("🌐 OSI Protocol Architecture Virtual Laboratory")

st.markdown("---")

# User Input
sender = st.text_input("Sender Name", "Alice")
receiver = st.text_input("Receiver Name", "Bob")
message = st.text_area("Enter Message", "Welcome to OSI Virtual Lab")

st.markdown("---")

layers = [
    "Application",
    "Presentation",
    "Session",
    "Transport",
    "Network",
    "Data Link",
    "Physical"
]

functions = {
    "Application":"Creates user data",
    "Presentation":"Encrypts/Formats data",
    "Session":"Creates communication session",
    "Transport":"Adds Port Number",
    "Network":"Adds IP Address",
    "Data Link":"Adds MAC Address",
    "Physical":"Converts into Bits"
}

pdu = {
    "Application":"Data",
    "Presentation":"Data",
    "Session":"Data",
    "Transport":"Segment",
    "Network":"Packet",
    "Data Link":"Frame",
    "Physical":"Bits"
}

if st.button("Start Encapsulation"):

    st.success(f"{sender} is sending a message to {receiver}")

    current = message

    for layer in layers:

        st.subheader(layer + " Layer")

        if layer=="Application":
            current=current

        elif layer=="Presentation":
            current="Encrypted("+current+")"

        elif layer=="Session":
            current={
                "Session ID":"SID1001",
                "Data":current
            }

        elif layer=="Transport":
            current={
                "Port":443,
                "Segment":current
            }

        elif layer=="Network":
            current={
                "Source IP":"192.168.1.10",
                "Destination IP":"192.168.1.20",
                "Packet":current
            }

        elif layer=="Data Link":
            current={
                "Source MAC":"AA:BB:CC:11",
                "Destination MAC":"DD:EE:FF:22",
                "Frame":current
            }

        elif layer=="Physical":
            current=' '.join(format(ord(x),'08b') for x in str(current))

        st.info(functions[layer])

        st.write("### PDU :",pdu[layer])

        st.code(str(current))

        time.sleep(1)

    st.success("Encapsulation Completed")

st.markdown("---")

if st.button("Transmit Packet"):

    st.subheader("Packet Transmission")

    progress=st.progress(0)

    status=st.empty()

    for i in range(101):

        progress.progress(i)

        status.write(f"Packet travelling : {i}%")

        time.sleep(0.03)

    st.success("Packet Successfully Delivered")

st.markdown("---")

if st.button("Decapsulation"):

    st.header("Receiver Side")

    reverse=[
        "Physical",
        "Data Link",
        "Network",
        "Transport",
        "Session",
        "Presentation",
        "Application"
    ]

    for layer in reverse:

        st.success(f"Removing {layer} Header")

        time.sleep(0.8)

    st.balloons()

    st.success("Original Message Received")

    st.code(message)

st.markdown("---")

st.header("OSI Layer Summary")

table=pd.DataFrame({

"Layer":[
"Application",
"Presentation",
"Session",
"Transport",
"Network",
"Data Link",
"Physical"],

"PDU":[
"Data",
"Data",
"Data",
"Segment",
"Packet",
"Frame",
"Bits"],

"Function":[
"User Interface",
"Encryption",
"Session Management",
"Reliable Delivery",
"Routing",
"MAC Addressing",
"Transmission"
]

})

st.table(table)

st.markdown("---")

st.header("Interactive Quiz")

question=st.radio(

"Which layer performs Routing?",

["Application",
"Presentation",
"Transport",
"Network"]

)

if st.button("Submit Quiz"):

    if question=="Network":

        st.success("Correct Answer")

    else:

        st.error("Wrong Answer")

st.markdown("---")

st.header("OSI Stack")

for layer in layers:

    st.markdown(f"### {layer}")

st.success("Virtual Lab Ready")