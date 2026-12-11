
import streamlit as st
import pandas as pd
import os
from datetime import date
from io import BytesIO
import plotly.express as px

# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="TiFi - Personal Finance Manager",
    page_icon="💸",
    layout="wide"
)

FILE_NAME = "expenses.csv"
columns = ["Date", "Category", "Amount", "Description"]


# =====================================
# 2. DARK THEME AND CUSTOM CSS
# =====================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #080816, #11112b);
    color: #FFFFFF;
}

[data-testid="stHeader"] {
    background: transparent;
}

h1 {
    color: #B99AFF !important;
    font-size: 42px !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #B99AFF !important;
    font-weight: 800 !important;
}

p {
    color: #E0E0F0;
}

/* FORM LABELS */

[data-testid="stForm"] label,
[data-testid="stForm"] label p,
[data-testid="stDateInput"] label,
[data-testid="stSelectbox"] label,
[data-testid="stNumberInput"] label,
[data-testid="stTextInput"] label {
    color: #B99AFF !important;
    font-weight: 800 !important;
    font-size: 16px !important;
}

/* TEXT INPUT */

div[data-baseweb="input"] input {
    background-color: #19152E !important;
    color: #FFFFFF !important;
    border: 1px solid #8B5CF6 !important;
    border-radius: 10px !important;
}

/* DATE INPUT */

div[data-testid="stDateInput"] input {
    background-color: #19152E !important;
    color: #FFFFFF !important;
    border: 1px solid #8B5CF6 !important;
    color-scheme: dark;
}

/* NUMBER INPUT */

div[data-testid="stNumberInput"] input {
    background-color: #19152E !important;
    color: #FFFFFF !important;
}

/* DROPDOWN */

div[data-baseweb="select"] > div {
    background-color: #19152E !important;
    border: 1px solid #8B5CF6 !important;
    border-radius: 10px !important;
}

div[data-baseweb="select"] * {
    color: #FFFFFF !important;
}

div[data-baseweb="popover"] {
    background-color: #19152E !important;
}

div[role="option"] {
    background-color: #19152E !important;
    color: #FFFFFF !important;
}

/* FORM CONTAINER */

[data-testid="stForm"] {
    background-color: #121226;
    border: 1px solid #7654B8;
    border-radius: 15px;
    padding: 22px;
}

/* BUTTONS */

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #7B2FF7, #00C6FF);
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    padding: 10px 20px;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    box-shadow: 0 0 15px #00C6FF;
}

/* DIVIDERS */

hr {
    border-color: #343052;
}

/* TABLE */

[data-testid="stDataFrame"] {
    border: 1px solid #7654B8;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# 3. LOAD EXPENSE DATA
# =====================================

if os.path.exists(FILE_NAME):
    try:
        expenses = pd.read_csv(FILE_NAME)

        for column in columns:
            if column not in expenses.columns:
                expenses[column] = ""

        expenses = expenses[columns]

        expenses["Amount"] = pd.to_numeric(
            expenses["Amount"], errors="coerce"
        ).fillna(0)

    except (pd.errors.EmptyDataError, pd.errors.ParserError):
        expenses = pd.DataFrame(columns=columns)

else:
    expenses = pd.DataFrame(columns=columns)


# =====================================
# 4. APP HEADER
# =====================================

st.title("💸 TiFi")

st.caption("SMART MONEY. BETTER YOU.")

st.markdown("""
<div style="
    background: #15152B;
    border: 1px solid #8B5CF6;
    border-left: 5px solid #00D9FF;
    border-radius: 12px;
    padding: 18px;
    color: #FFFFFF;
    font-size: 18px;
">
    ✨ Welcome to TiFi! Your money, your control.
</div>
""", unsafe_allow_html=True)

st.divider()


# =====================================
# 5. EXPENSE DASHBOARD
# =====================================

st.subheader("📊 My Expense Dashboard")

total_expenses = expenses["Amount"].sum()
total_transactions = len(expenses)

average_expense = (
    total_expenses / total_transactions
    if total_transactions > 0 else 0
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div style="
        background:#19152E;
        padding:22px;
        border-radius:15px;
        border:1px solid #8B5CF6;
    ">
        <h4 style="color:#B99AFF;">💰 Total Expenses</h4>
        <h2 style="color:#FFFFFF;">₹{total_expenses:,.2f}</h2>
        <p style="color:#B99AFF;">Your total spending</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div style="
        background:#10252D;
        padding:22px;
        border-radius:15px;
        border:1px solid #00D9FF;
    ">
        <h4 style="color:#00D9FF;">🛒 Transactions</h4>
        <h2 style="color:#FFFFFF;">{total_transactions}</h2>
        <p style="color:#8ADFFF;">Total entries</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div style="
        background:#2A1925;
        padding:22px;
        border-radius:15px;
        border:1px solid #FF69B4;
    ">
        <h4 style="color:#FF91C8;">📊 Average Expense</h4>
        <h2 style="color:#FFFFFF;">₹{average_expense:,.2f}</h2>
        <p style="color:#FF91C8;">Per transaction</p>
    </div>
    """, unsafe_allow_html=True)


# =====================================
# 6. ADD NEW EXPENSE
# =====================================

st.divider()

st.subheader("➕ Add New Expense")

with st.form("expense_form"):

    expense_date = st.date_input("📅 Expense Date")

    category = st.selectbox(
        "📂 Select Category",
        [
            "Food",
            "Travel",
            "Shopping",
            "Bills",
            "Education",
            "Health",
            "Other"
        ]
    )

    amount = st.number_input(
        "💰 Enter Amount (₹)",
        min_value=0.0,
        step=10.0
    )

    description = st.text_input(
        "📝 Enter Description"
    )

    submit = st.form_submit_button("➕ Add Expense")

    if submit:

        if amount <= 0:
            st.warning("Please enter an amount greater than zero.")

        else:

            new_expense = pd.DataFrame([{
                "Date": str(expense_date),
                "Category": category,
                "Amount": amount,
                "Description": description
            }])

            expenses = pd.concat(
                [expenses, new_expense],
                ignore_index=True
            )

            expenses.to_csv(FILE_NAME, index=False)

            st.session_state["expense_added"] = True

            st.rerun()


# =====================================
# 7. SUCCESS MESSAGE
# =====================================

if st.session_state.pop("expense_added", False):
    st.success("🎉 Expense saved successfully!")




# =====================================
# 8. EXPENSE HISTORY + FILTER + EDIT + DELETE
# =====================================

st.divider()
st.subheader("📋 Expense History")

if not expenses.empty:

    expenses = expenses.reset_index(drop=True)

    # CATEGORY FILTER
    st.markdown("#### 🔍 Filter by Category")

    category_options = ["All Categories"] + sorted(
        expenses["Category"].dropna().astype(str).unique().tolist()
    )

    selected_filter = st.selectbox(
        "Select Category",
        category_options
    )

    filtered_expenses = expenses.copy()

    if selected_filter != "All Categories":
        filtered_expenses = filtered_expenses[
            filtered_expenses["Category"] == selected_filter
        ]

    # DATE RANGE FILTER
    st.markdown("#### 📅 Filter by Date Range")

    valid_dates = pd.to_datetime(expenses["Date"], errors="coerce").dropna()

    if not valid_dates.empty:
        minimum_date = valid_dates.min().date()
        maximum_date = valid_dates.max().date()

        date_col1, date_col2 = st.columns(2)

        with date_col1:
            start_date = st.date_input(
                "From Date",
                value=minimum_date,
                key="history_start_date"
            )

        with date_col2:
            end_date = st.date_input(
                "To Date",
                value=maximum_date,
                key="history_end_date"
            )

        if start_date > end_date:
            st.warning("From Date cannot be after To Date.")
            filtered_expenses = filtered_expenses.iloc[0:0]
        else:
            expense_dates = pd.to_datetime(
                filtered_expenses["Date"], errors="coerce"
            ).dt.date
            filtered_expenses = filtered_expenses[
                expense_dates.notna()
                & (expense_dates >= start_date)
                & (expense_dates <= end_date)
            ]

    st.markdown("#### 📋 Filtered Expense Records")

    st.dataframe(
        filtered_expenses,
        width="stretch",
        hide_index=True
    )

    # DOWNLOAD REPORTS
    st.markdown("#### 📥 Download Expense Report")

    download_col1, download_col2 = st.columns(2)

    csv_data = filtered_expenses.to_csv(index=False).encode("utf-8")

    with download_col1:
        st.download_button(
            label="⬇️ Download CSV",
            data=csv_data,
            file_name="tifi_expense_report.csv",
            mime="text/csv",
            width="stretch"
        )

    excel_buffer = BytesIO()
    with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
        filtered_expenses.to_excel(
            writer, index=False, sheet_name="Expenses"
        )
    excel_data = excel_buffer.getvalue()

    with download_col2:
        st.download_button(
            label="⬇️ Download Excel",
            data=excel_data,
            file_name="tifi_expense_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            width="stretch"
        )

    st.divider()
    st.subheader("✏️ Manage Expenses")

    expense_options = [
        f"{i + 1}. {row['Date']} | {row['Category']} | ₹{row['Amount']:.2f}"
        for i, row in expenses.iterrows()
    ]

    selected_expense = st.selectbox(
        "Select Expense to Edit or Delete",
        range(len(expense_options)),
        format_func=lambda x: expense_options[x]
    )

    selected_row = expenses.iloc[selected_expense]

    # EDIT EXPENSE

    st.markdown("#### ✏️ Edit Selected Expense")

    with st.form("edit_expense_form"):

        saved_edit_date = pd.to_datetime(
            selected_row["Date"], errors="coerce"
        )
        if pd.isna(saved_edit_date):
            saved_edit_date = pd.Timestamp(date.today())

        edit_date = st.date_input(
            "📅 Edit Date",
            value=saved_edit_date.date()
        )

        categories = [
            "Food", "Travel", "Shopping", "Bills",
            "Education", "Health", "Other"
        ]

        current_category = selected_row["Category"]

        if current_category not in categories:
            categories.append(current_category)

        edit_category = st.selectbox(
            "📂 Edit Category",
            categories,
            index=categories.index(current_category)
        )

        edit_amount = st.number_input(
            "💰 Edit Amount (₹)",
            min_value=0.0,
            value=float(selected_row["Amount"]),
            step=10.0
        )

        edit_description = st.text_input(
            "📝 Edit Description",
            value=str(selected_row["Description"])
        )

        update_button = st.form_submit_button("💾 Update Expense")

        if update_button:

            if edit_amount <= 0:
                st.warning("Amount must be greater than zero.")

            else:
                expenses.loc[selected_expense, "Date"] = str(edit_date)
                expenses.loc[selected_expense, "Category"] = edit_category
                expenses.loc[selected_expense, "Amount"] = edit_amount
                expenses.loc[selected_expense, "Description"] = edit_description

                expenses.to_csv(FILE_NAME, index=False)

                st.success("Expense updated successfully!")
                st.rerun()

    # DELETE EXPENSE

    st.markdown("#### 🗑️ Delete Selected Expense")

    if st.button("🗑️ Delete Expense", type="secondary"):

        expenses = expenses.drop(
            index=selected_expense
        ).reset_index(drop=True)

        expenses.to_csv(FILE_NAME, index=False)

        st.success("Expense deleted successfully!")
        st.rerun()

else:
    st.info("No expenses added yet. Start by adding your first expense!")



# =====================================
# 9. SPENDING ANALYTICS
# =====================================

st.divider()

st.subheader("📊 Spending Analytics")

if not expenses.empty:

    chart_df = expenses.copy()

    chart_df["Amount"] = pd.to_numeric(
        chart_df["Amount"], errors="coerce"
    ).fillna(0)

    category_data = (
        chart_df.groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    chart_colors = [
        "#A78BFA",
        "#22D3EE",
        "#F472B6",
        "#FBBF24",
        "#34D399",
        "#FB7185",
        "#818CF8"
    ]

    col1, col2 = st.columns(2)

    # PIE CHART

    with col1:

        st.markdown("#### 🍩 Spending by Category")

        fig_pie = px.pie(
            category_data,
            names="Category",
            values="Amount",
            hole=0.5,
            title="Category-wise Expenses",
            color_discrete_sequence=chart_colors
        )

        fig_pie.update_layout(
            template="plotly_dark",
            paper_bgcolor="#11112B",
            plot_bgcolor="#11112B",
            font_color="white",
            title_font_color="#B99AFF",
            legend_font_color="white"
        )

        st.plotly_chart(
            fig_pie,
            width="stretch"
        )

    # CATEGORY BAR CHART

    with col2:

        st.markdown("#### 📊 Category Comparison")

        fig_bar = px.bar(
            category_data,
            x="Category",
            y="Amount",
            color="Category",
            title="Expenses by Category",
            color_discrete_sequence=chart_colors
        )

        fig_bar.update_layout(
            template="plotly_dark",
            paper_bgcolor="#11112B",
            plot_bgcolor="#11112B",
            font_color="white",
            title_font_color="#B99AFF",
            showlegend=False
        )

        st.plotly_chart(
            fig_bar,
            width="stretch"
        )

    # MONTHLY SPENDING CHART

    st.markdown("#### 📅 Monthly Spending")

    chart_df["Date"] = pd.to_datetime(
        chart_df["Date"], errors="coerce"
    )

    chart_df = chart_df.dropna(subset=["Date"])

    chart_df["Month"] = chart_df["Date"].dt.to_period("M")

    monthly_data = (
        chart_df.groupby("Month")["Amount"]
        .sum()
        .reset_index()
    )

    if not monthly_data.empty:

        monthly_data["Month"] = monthly_data["Month"].astype(str)

        fig_month = px.bar(
            monthly_data,
            x="Month",
            y="Amount",
            title="Monthly Expense Trend",
            text_auto=True,
            color_discrete_sequence=["#A78BFA"]
        )

        fig_month.update_layout(
            template="plotly_dark",
            paper_bgcolor="#11112B",
            plot_bgcolor="#11112B",
            font_color="white",
            title_font_color="#B99AFF"
        )

        st.plotly_chart(
            fig_month,
            width="stretch"
        )

else:

    st.info("Add your first expense to see spending analytics.")


# =====================================
# 10. FOOTER
# =====================================

st.divider()

st.caption("💜 TiFi | Smart Money. Better You.")
