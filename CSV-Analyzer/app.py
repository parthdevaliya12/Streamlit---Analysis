import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

# Page configuration
st.set_page_config(page_title="CSV Data Analyzer", layout="wide", page_icon="📊")

def main():
    st.sidebar.title("Navigation 🧭")
    options = ["Home", "Upload CSV", "Data Preview", "Data Analysis", "Charts", "Search Columns", "About"]
    choice = st.sidebar.radio("Go to:", options)

    if "df" not in st.session_state:
        st.session_state.df = None
    if "file_name" not in st.session_state:
        st.session_state.file_name = None

    if choice == "Home":
        st.title("📊 CSV Data Analyzer")
        st.write("Welcome to the CSV Data Analyzer! This simple and clean Streamlit application allows you to upload a CSV file and perform basic data analysis and visualization.")
        
        st.subheader("How to use this app:")
        st.info(
            """
            1. Go to **Upload CSV** from the sidebar to upload your dataset.
            2. Visit **Data Preview** to view the raw data and column details.
            3. Use **Data Analysis** to get statistical summaries and check for missing values.
            4. Explore **Charts** to visualize numeric and categorical columns.
            5. Use **Search Columns** to find unique values in specific columns.
            6. Download your dataset after analysis if needed.
            """
        )

    elif choice == "Upload CSV":
        st.title("📤 Upload CSV File")
        uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])
        
        if uploaded_file is not None:
            try:
                st.session_state.df = pd.read_csv(uploaded_file)
                st.session_state.file_name = uploaded_file.name
                st.success(f"Successfully uploaded: {st.session_state.file_name}")
            except Exception as e:
                st.error(f"Error reading the CSV file: {e}")
        else:
            if st.session_state.df is not None:
                st.info(f"Currently loaded file: {st.session_state.file_name}")

    elif choice == "Data Preview":
        st.title("👀 Data Preview")
        
        if st.session_state.df is not None:
            df = st.session_state.df
            
            st.subheader("First 10 Rows")
            st.dataframe(df.head(10))
            
            col1, col2 = st.columns(2)
            with col1:
                st.info(f"**Number of Rows:** {df.shape[0]}")
            with col2:
                st.info(f"**Number of Columns:** {df.shape[1]}")
                
            st.subheader("Column Names")
            st.write(df.columns.tolist())
        else:
            st.warning("Please upload a CSV file first from the 'Upload CSV' section.")

    elif choice == "Data Analysis":
        st.title("📈 Data Analysis")
        
        if st.session_state.df is not None:
            df = st.session_state.df
            
            col1, col2 = st.columns(2)
            with col1:
                st.subheader("Dataset Shape")
                st.write(f"**Rows:** {df.shape[0]}")
                st.write(f"**Columns:** {df.shape[1]}")
                
            with col2:
                st.subheader("Data Types")
                st.dataframe(df.dtypes.astype(str), use_container_width=True)
                
            st.subheader("Missing Values")
            missing_data = df.isnull().sum()
            st.dataframe(missing_data[missing_data > 0] if missing_data.any() else pd.DataFrame({"Missing Values": ["No missing values found!"]}))
            
            st.subheader("Summary Statistics")
            st.dataframe(df.describe())
            
            st.subheader("Download Dataset")
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Analyzed CSV",
                data=csv,
                file_name=st.session_state.file_name,
                mime='text/csv',
            )
        else:
            st.warning("Please upload a CSV file first from the 'Upload CSV' section.")

    elif choice == "Charts":
        st.title("📊 Data Visualization")
        
        if st.session_state.df is not None:
            df = st.session_state.df
            numeric_columns = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
            categorical_columns = df.select_dtypes(include=['object', 'category']).columns.tolist()
            
            chart_type = st.selectbox("Select Chart Type", ["Bar Chart", "Line Chart", "Histogram", "Pie Chart", "Scatter Plot"])
            
            if chart_type in ["Bar Chart", "Line Chart", "Histogram"]:
                if numeric_columns:
                    column = st.selectbox("Select a numeric column", numeric_columns)
                    
                    if chart_type == "Bar Chart":
                        st.bar_chart(df[column])
                    elif chart_type == "Line Chart":
                        st.line_chart(df[column])
                    elif chart_type == "Histogram":
                        fig = px.histogram(df, x=column, title=f"Histogram of {column}")
                        st.plotly_chart(fig, use_container_width=True)
                else:
                    st.warning("No numeric columns found in the dataset for this chart.")
                    
            elif chart_type == "Pie Chart":
                if categorical_columns:
                    column = st.selectbox("Select a categorical column", categorical_columns)
                    value_counts = df[column].value_counts().reset_index()
                    value_counts.columns = [column, 'count']
                    fig = px.pie(value_counts, names=column, values='count', title=f"Pie Chart of {column}")
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.warning("No categorical columns found in the dataset for this chart.")
                    
            elif chart_type == "Scatter Plot":
                if len(numeric_columns) >= 2:
                    col1, col2 = st.columns(2)
                    with col1:
                        x_col = st.selectbox("Select X-axis column", numeric_columns)
                    with col2:
                        y_col = st.selectbox("Select Y-axis column", numeric_columns)
                    
                    if x_col and y_col:
                        fig = px.scatter(df, x=x_col, y=y_col, title=f"Scatter Plot: {x_col} vs {y_col}")
                        st.plotly_chart(fig, use_container_width=True)
                else:
                    st.warning("At least two numeric columns are required for a scatter plot.")
                    
        else:
            st.warning("Please upload a CSV file first from the 'Upload CSV' section.")

    elif choice == "Search Columns":
        st.title("🔍 Search Columns")
        
        if st.session_state.df is not None:
            df = st.session_state.df
            column = st.selectbox("Select a column to view unique values", df.columns)
            
            unique_values = df[column].dropna().unique()
            st.write(f"**Total unique values:** {len(unique_values)}")
            st.dataframe(pd.DataFrame({f"Unique Values in '{column}'": unique_values}), use_container_width=True)
        else:
            st.warning("Please upload a CSV file first from the 'Upload CSV' section.")

    elif choice == "About":
        st.title("ℹ️ About This Project")
        
        st.write("### Project Name: CSV Data Analyzer")
        st.write("**Technologies Used:**")
        st.write("- Python 🐍")
        st.write("- Streamlit 👑")
        st.write("- Pandas 🐼")
        st.write("- Matplotlib 📈")
        st.write("- Plotly Express 📊")
        
        st.write("---")
        st.write("👨‍💻 **Developer:** [Parth Devaliya]")
        st.write("🔗 **GitHub Repository:** [https://github.com/parthdevaliya12]")

if __name__ == "__main__":
    main()
