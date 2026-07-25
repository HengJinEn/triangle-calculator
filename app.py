import streamlit as st

from calculator import TriangleCalculator
from history import HistoryManager


# ============================================================
# Page Configuration
# ============================================================

st.set_page_config(
    page_title="Triangle Calculator",
    page_icon="🔺",
    layout="wide",
)


# ============================================================
# Initialize Database
# ============================================================

history_db = HistoryManager()


# ============================================================
# Session State
# ============================================================

if "digits_widget" not in st.session_state:
    st.session_state.digits_widget = ""

if "digits" not in st.session_state:
    st.session_state.digits = ""

if "result" not in st.session_state:
    st.session_state.result = None

if "selected_history" not in st.session_state:
    st.session_state.selected_history = None


# ============================================================
# Callbacks
# ============================================================
# Every place that changes st.session_state.digits_widget now
# lives in a callback (on_click / on_change). Streamlit runs
# callbacks BEFORE the script reruns, so it's always safe to set
# a widget's own session_state key here — regardless of where
# the button happens to sit on the page.

def calculate_triangle():
    value = st.session_state.digits_widget

    if len(value) < 2:
        return

    try:
        result = TriangleCalculator.calculate(value)
        history_db.save(result)

        st.session_state.result = result
        st.session_state.digits = value
        st.session_state.selected_history = None

    except Exception as e:
        st.session_state.result = None
        st.error(str(e))


def load_history_item(item):
    st.session_state.digits_widget = item["input"]
    st.session_state.digits = item["input"]
    st.session_state.result = item
    st.session_state.selected_history = item["id"]


def delete_history_item(item_id):
    history_db.delete(item_id)
    st.session_state.result = None


def clear_all_history():
    history_db.clear()
    st.session_state.result = None
    st.session_state.selected_history = None


def clear_input():
    st.session_state.digits_widget = ""
    st.session_state.digits = ""
    st.session_state.result = None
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


.result-card{

    border-radius:12px;

    padding:20px;

}

.input-box{
    
    font-size:20px;
    border: 1px solid #ccc;
    border-radius: 10px;
    display:flex;
    justify-content:center;
    align-items:center;
    height:50px;
    width:50px;
}


.sum-card{

    border-radius:10px;
    
    border: 1px solid #ccc;

    padding:10px;

    text-align:center;

    font-size:20px;

    font-weight:bold;


}


.history-title{

    font-size:22px;

    font-weight:bold;

}


</style>

""", unsafe_allow_html=True)


# ============================================================
# Sidebar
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
        for item in history:
            selected = (
                st.session_state.selected_history
                == item["id"]
            )

            col1, col2 = st.columns([4, 1])

            with col1:
                st.button(
                    f"{item['input']} → {item['final']}",
                    key=f"load_{item['id']}",
                    use_container_width=True,
                    type="primary" if selected else "secondary",
                    on_click=load_history_item,
                    args=(item,)
                )

            with col2:
                st.button(
                    "🗑",
                    key=f"delete_{item['id']}",
                    use_container_width=True,
                    on_click=delete_history_item,
                    args=(item["id"],)
                )

    st.divider()

    st.button(
        "🗑 Clear History",
        use_container_width=True,
        on_click=clear_all_history
    )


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
    key="digits_widget",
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
    st.button(
        "🧹 Clear",
        use_container_width=True,
        on_click=clear_input
    )

with col2:
    st.button(
        "🧮 Calculate",
        use_container_width=True,
        disabled=len(st.session_state.digits_widget) < 2,
        on_click=calculate_triangle
    )


# ============================================================
# Result
# ============================================================

if st.session_state.result:
    result = st.session_state.result
    triangle = result["triangle"]

    st.divider()
    st.subheader("🔺 Result")


    if triangle: 
        max_cols = len(triangle[0]) 
        for row in triangle: 
            # 2. Always create max_cols number of columns for consistent sizing 
            cols = st.columns(max_cols) 
            # 3. Calculate how many empty columns to skip for right-alignment 
            offset = max_cols - len(row) 
            for i, digit in enumerate(row): 
                # 4. Place the digit in the offset column 
                with cols[offset + i]: 
                    st.markdown( f""" <div class='input-box' font-size="22px"> {digit} </div> """, unsafe_allow_html=True ) 
                    st.write("")
    html = f"""

<div class="result-card">


<pre style="
font-family:'Courier New', monospace;
font-size:30px;
font-weight:bold;
line-height:1.8;
color:#0E76FD;
">



</pre>



<div style="
display:flex;
gap:15px;
">


<div class="sum-card" style="flex:1">

⬅ Left


{result['left']}

</div>



<div class="sum-card" style="flex:1">

⬆ Top



{result['top']}

</div>



<div class="sum-card" style="flex:1">

➡ Right


{result['right']}

</div>


</div>



<br>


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
        html,
        unsafe_allow_html=True
    )

    with st.expander("View Triangle Data"):
        for i, row in enumerate(triangle, start=1):
            st.write(
                f"Row {i}: {row}"
            )