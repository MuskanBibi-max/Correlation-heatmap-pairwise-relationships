**Correlation Heatmap & Pairwise Relationship Analysis**
**Project Description**

This project performs Exploratory Data Analysis (EDA) to examine relationships between numerical variables in a dataset. Using Pearson correlation, the project identifies how strongly variables are related and visualizes these relationships using a correlation heatmap and pairplot.

The purpose of this analysis is to understand data patterns, detect positive or negative relationships, and support further data-driven decision-making.

**Objectives**

Compute Pearson correlation coefficients between numeric features.

Visualize relationships using a correlation heatmap.

Explore pairwise relationships using scatter matrix plots.

Identify strongest positive and negative correlations.

Export visualization results for reporting.

**Technologies Used**
Tool	Purpose
Python	Programming language
Pandas	Data manipulation and analysis
NumPy	Numerical operations
Seaborn	Statistical data visualization
Matplotlib	Plotting and exporting charts

**Dataset Description**
The dataset used in this project contains sample sales data with the following variables:

Column	Description
Sales	Total sales amount
Profit	Profit generated
Discount	Discount applied to sales
Quantity	Number of items sold
Shipping_Cost	Shipping cost per order

Each row represents a transaction record.

**⚙️ Project Workflow**

Import required Python libraries.

Load or generate the dataset.

Select numeric columns for analysis.

Compute Pearson correlation matrix.

Visualize correlations using a heatmap.

Generate a pairplot to inspect relationships between variables.

Save visualizations as PNG files.

**📈Output Visualizations
Correlation Heatmap**

Shows the strength and direction of relationships between variables.

Red → Positive correlation

Blue → Negative correlation

Values range from -1 to +1

Output file:

correlation_heatmap.png
Pairplot

Displays scatterplots between every pair of variables to visually inspect patterns and trends.

Output file:

pairplot.png
**📊 Key Insights**

Sales and Profit show a strong positive correlation.

Discount tends to negatively impact Profit.

Quantity has a moderate relationship with Sales.

Pairwise scatterplots confirm these relationships visually.

**🚀How to Run the Project**
Step 1: Install Python dependencies
pip install pandas numpy seaborn matplotlib
Step 2: Run the script
python project3.py

The program will automatically generate the visualization plots.

 **Project Structure**
Correlation-Analysis-Project/
│
├── project3.py
├── sales_data.csv
├── correlation_heatmap.png
├── pairplot.png
└── README.md

**Conclusion**

This project demonstrates how correlation analysis and visualization techniques can reveal hidden relationships within a dataset. Heatmaps and pairplots are powerful tools used in exploratory data analysis (EDA) and machine learning preprocessing.
