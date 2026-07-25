import streamlit as st

from calculator import TriangleCalculator
from history import HistoryManager


# ============================================================
# Initialize Database
# ============================================================

history_db = HistoryManager()


# ============================================================
# Calculation Function
# ============================================================

def calculate_triangle():

    value = st.session_state.digits

    if len(value) < 2:
        return

    try:

        result = TriangleCalculator.calculate(value)

        history_db.save(result)

        st.session_state.result = result

        st.session_state.selected_history = None

    except Exception as e:

        st.session_state.result = None
        st.error(str(e))


# ============================================================
# Page Configuration
# ============================================================

st.set_page_config(
    page_title="Triangle Calculator",
    page_icon="🔺",
    layout="wide",
)


# ============================================================
# Session State
# ============================================================

if "digits" not in st.session_state:
    st.session_state.digits = ""

if "result" not in st.session_state:
    st.session_state.result = None

if "selected_history" not in st.session_state:
    st.session_state.selected_history = None


# ============================================================
# CSS
# ============================================================

st.markdown("""

<style>


.block-container{
    padding-top:2rem;
}


.title{

    text-align:center;

    font-size:40px;

    font-weight:bold;

    color:#0E76FD;

}


.subtitle{

    text-align:center;

    color:gray;

    margin-bottom:25px;

}


.input-box{

    border:2px solid #0E76FD;

    border-radius:10px;

    text-align:center;

    padding:15px;

    font-size:30px;

    font-weight:bold;

    width:55px;

}


.result-card{

    border-radius:12px;

    background:#F5F7FA;

    padding:20px;

    margin-top:20px;

}


.sum-card{

    border-radius:10px;

    background:#EEF5FF;

    padding:10px;

    text-align:center;

    font-size:22px;

    font-weight:bold;

    color:black;

}


.history-title{

    font-size:22px;

    font-weight:bold;

}


</style>

""", unsafe_allow_html=True)


# ============================================================
# Sidebar History
# ============================================================

with st.sidebar:


    st.markdown(
        "<div class='history-title'>📜 History</div>",
        unsafe_allow_html=True
    )


    history = history_db.get_all()


    if not history:

        st.info("No calculation yet.")


    else:

        st.caption(
            f"{len(history)} saved calculation(s)"
        )


        for item in history:


            label = (
                f"{item['input']} → {item['final']}"
            )


            selected = (
                st.session_state.selected_history
                == item["id"]
            )


            col1, col2 = st.columns([4,1])


            with col1:


                if st.button(
                    label,
                    key=f"load_{item['id']}",
                    use_container_width=True,
                    type="primary" if selected else "secondary"
                ):


                    st.session_state.result = item

                    st.session_state.digits = item["input"]

                    st.session_state.selected_history = item["id"]

                    st.rerun()



            with col2:


                if st.button(
                    "🗑",
                    key=f"delete_{item['id']}",
                    use_container_width=True
                ):


                    history_db.delete(item["id"])

                    st.session_state.result = None

                    st.rerun()



    st.divider()



    if st.button(
        "🗑 Clear History",
        use_container_width=True
    ):

        history_db.clear()

        st.session_state.result = None

        st.session_state.selected_history = None

        st.rerun()



# ============================================================
# Header
# ============================================================

st.markdown(
    "<div class='title'>🔺 Triangle Calculator</div>",
    unsafe_allow_html=True
)


st.markdown(
    "<div class='subtitle'>Right-to-left Triangle Calculator</div>",
    unsafe_allow_html=True
)


st.divider()



# ============================================================
# Input
# ============================================================

st.subheader("Enter Number")


st.text_input(

    "Number",

    key="digits",

    max_chars=30,

    placeholder="Example: 56751",

    label_visibility="collapsed",

    on_change=calculate_triangle

)



# ============================================================
# Buttons
# ============================================================

col1, col2 = st.columns(2)



with col1:


    if st.button(
        "🧹 Clear",
        use_container_width=True
    ):


        st.session_state.digits = ""

        st.session_state.result = None

        st.session_state.selected_history = None

        st.rerun()



with col2:


    if st.button(
        "🧮 Calculate",
        use_container_width=True,
        disabled=len(st.session_state.digits) < 2
    ):

        calculate_triangle()

        st.rerun()



# ============================================================
# Result
# ============================================================

if st.session_state.result:


    result = st.session_state.result

    triangle = result["triangle"]


    st.divider()

    st.subheader("🔺 Result")



    # -----------------------------
    # Triangle Display
    # -----------------------------

    triangle_text = ""


    for i,row in enumerate(triangle):

        triangle_text += (
            "    " * i
            +
            "  ".join(map(str,row))
            +
            "\n"
        )


    card_html = f"""

<div class="result-card">


<pre style="
font-family:'Courier New', monospace;
font-size:30px;
font-weight:bold;
line-height:1.8;
color:#0E76FD;
">

{triangle_text}

</pre>



<div style="
display:flex;
gap:15px;
margin-bottom:20px;
">


<div class="sum-card" style="flex:1;">
<div style="font-size:14px;">
⬅ Left
</div>
{result['left']}
</div>



<div class="sum-card" style="flex:1;">
<div style="font-size:14px;">
⬆ Top
</div>
{result['top']}
</div>



<div class="sum-card" style="flex:1;">
<div style="font-size:14px;">
➡ Right
</div>
{result['right']}
</div>


</div>



<div style="
text-align:center;
font-size:20px;
font-weight:bold;
color:#0E76FD;
">

✅ Final Digit : {result['final']}

</div>


</div>

"""


    st.markdown(
        card_html,
        unsafe_allow_html=True
    )



    # -----------------------------
    # Details
    # -----------------------------

    with st.expander(
        "View Triangle Data"
    ):

        for i,row in enumerate(
            triangle,
            start=1
        ):

            st.write(
                f"Row {i}: {row}"
            )