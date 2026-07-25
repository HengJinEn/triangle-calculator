import streamlit as st

from calculator import TriangleCalculator
from history import HistoryManager

def calculate_triangle():

    if len(st.session_state.digits) >= 2:

        try:

            result = TriangleCalculator.calculate(
                st.session_state.digits
            )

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
# Initialize Database
# ============================================================

history_db = HistoryManager()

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
    padding-bottom:2rem;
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
    color:#000000;

}

.history-title{

    font-size:22px;

    font-weight:bold;

    margin-bottom:15px;

}

</style>

""", unsafe_allow_html=True)

# ============================================================
# Sidebar
# ============================================================

with st.sidebar:

    st.markdown(
        "<div class='history-title'>📜 History</div>",
        unsafe_allow_html=True,
    )

    history = history_db.get_all()

    if len(history) == 0:

        st.info("No calculation yet.")

    else:

        st.caption(f"{len(history)} saved calculation(s)")

        for item in history:

            label = f'{item["input"]} → {item["final"]}'

            is_selected = st.session_state.selected_history == item["id"]

            col_load, col_del = st.columns([4, 1])

            with col_load:

                if st.button(
                    label,
                    key=f'history_{item["id"]}',
                    use_container_width=True,
                    type="primary" if is_selected else "secondary",
                ):

                    st.session_state.result = item

                    st.session_state.digits = item["input"]

                    st.session_state.selected_history = item["id"]

                    st.rerun()

            with col_del:

                if st.button("🗑", key=f'delete_{item["id"]}', use_container_width=True):

                    history_db.delete(item["id"])

                    if st.session_state.selected_history == item["id"]:

                        st.session_state.result = None

                        st.session_state.digits = ""

                        st.session_state.selected_history = None

                    st.rerun()

    st.divider()

    if st.button("🗑 Clear History", use_container_width=True):

        history_db.clear()

        st.session_state.result = None

        st.session_state.digits = ""

        st.session_state.selected_history = None

        st.rerun()

# ============================================================
# Header
# ============================================================

st.markdown(
    "<div class='title'>🔺 Triangle Calculator</div>",
    unsafe_allow_html=True,
)

st.markdown(
    "<div class='subtitle'>Right-to-left Triangle Calculator</div>",
    unsafe_allow_html=True,
)

st.divider()

# ============================================================
# Number Input
# ============================================================

st.subheader("Enter Number")

number = st.text_input(

    "Number",

    value=st.session_state.digits,

    max_chars=30,

    placeholder="Example: 56751",

    label_visibility="collapsed",

    key="digits",

    on_change=calculate_triangle

)

number = "".join([c for c in number if c.isdigit()])





# ============================================================
# Buttons
# ============================================================

col2, col3 = st.columns(2)

with col2:

    if st.button("🧹 Clear", use_container_width=True):

        st.session_state.digits = ""

        st.session_state.result = None

        st.session_state.selected_history = None

        st.rerun()

with col3:

    calculate = st.button(
        "🧮 Calculate",
        use_container_width=True,
        disabled=len(st.session_state.digits) < 2,
    )

# ============================================================
# Perform Calculation
# ============================================================

if calculate:
    calculate_triangle()
    st.rerun()
        
# ============================================================
# Display Result
# ============================================================
# ============================================================
# Display Result
# ============================================================

if st.session_state.result:
    result = st.session_state.result
    triangle = result["triangle"]

    st.divider()
    st.subheader("🔺 Result")
    
    # 1. Find the maximum width (the length of the first row)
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
                    st.markdown(
                        f"""
                        <div class='input-box'>
                            {digit}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
            st.write("")
    # ---------------------------------------
    # Render Triangle
    # ---------------------------------------

    card_html = f"""
    <div class='result-card'>

    <div style="
        display:flex;
        justify-content:center;
        margin-bottom:25px;
    ">

    <pre style="
        font-family:'Courier New', monospace;
        font-size:30px;
        font-weight:bold;
        line-height:1.8;
        text-align:left;
        font-color:#0E76FD;
    ">
    </pre>

    </div>
   
    <div style="
        display:flex;
        gap:15px;
        margin-bottom:20px;
    ">

    <div class="sum-card" style="flex:1;">
    <div style="font-size:14px; font-weight:normal; ">
    ⬅ Left
    </div>
    {result['left']}
    </div>


    <div class="sum-card" style="flex:1;">
    <div style="font-size:14px; font-weight:normal;">
    ⬆ Top
    </div>
    {result['top']}
    </div>


    <div class="sum-card" style="flex:1;">
    <div style="font-size:14px; font-weight:normal;">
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
    
    st.markdown(card_html, unsafe_allow_html=True)

    # ---------------------------------------
    # Expandable Details
    # ---------------------------------------
    with st.expander("View Triangle Data"):
        for index, row in enumerate(triangle, start=1):
            st.write(f"Row {index}: {row}")