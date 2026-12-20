# Python Analytics & Dashboard Suite

A comprehensive collection of data analysis, visualization, and automation tools built with modern Python frameworks. Includes Streamlit web apps, Tkinter desktop applications, Bokeh dashboards, Dash interactive visualizations, and reusable components library.

---

## 📋 Table of Contents

1. [Quick Start](#quick-start)
2. [Project Overview](#project-overview)
3. [Installation](#installation)
4. [Projects](#projects)
5. [Technologies](#technologies)
6. [Running Applications](#running-applications)
7. [Documentation](#documentation)
8. [Troubleshooting](#troubleshooting)

---

## Quick Start

### Install All Dependencies
```bash
pip install -r requirement.txt
```

### Run Any Project
```bash
# Streamlit web apps
streamlit run Streamlit.py
streamlit run Streamlit_Seo.py
streamlit run Request.py

# Tkinter desktop apps
python Tkinter.py
python Tkinter-(2).py

# Bokeh interactive dashboard
bokeh serve main.py

# Dash analytics dashboard
python main_.py
```

---

## Project Overview

This suite consists of **5 integrated projects**:

### 1️⃣ **SEO Analysis Tools** (Web & Desktop)
- **Purpose**: Website SEO analysis and CSV data visualization
- **Components**: Streamlit CSV viewer, Streamlit SEO analyzer, Tkinter SEO analyzer
- **Tech**: Streamlit, Tkinter, BeautifulSoup, Requests, Pandas

### 2️⃣ **Tkinter Utilities** (Desktop)
- **Purpose**: Desktop-based SEO analysis and calculations
- **Components**: Advanced SEO analyzer, Calculator
- **Tech**: Tkinter, BeautifulSoup, Requests

### 3️⃣ **Flight Analytics Dashboard** (Bokeh)
- **Purpose**: Interactive visualization of flight delay data
- **Components**: Histogram analysis, delay table, routes analysis
- **Tech**: Bokeh, Pandas, NumPy

### 4️⃣ **EPA Fuel Economy Dashboard** (Dash)
- **Purpose**: Vehicle fuel efficiency and energy analysis
- **Components**: Simple & advanced dashboards with filtering
- **Tech**: Dash, Plotly, Pandas, Bootstrap Components

### 5️⃣ **Streamlit Examples Library**
- **Purpose**: Learning resource with 9 reusable components
- **Components**: API integration, state management, forms, charts, caching
- **Tech**: Streamlit, Pandas, Requests

---

## Installation

### Prerequisites
```bash
Python 3.7+ 
pip
```

### Step 1: Clone Repository
```bash
git clone <repository-url>
cd <repository-directory>
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install All Dependencies
```bash
pip install -r requirement.txt
```

### Step 4: Verify Installation
```bash
streamlit --version
bokeh --version
python -c "import dash; print(dash.__version__)"
```

---

# 🎯 Projects

---

## Project 1: SEO Analysis Tools

### Overview
Comprehensive tools for website SEO analysis combining web and desktop interfaces for quick analysis and batch processing.

### Files
```
├── Streamlit.py              # CSV uploader & viewer
├── Streamlit_Seo.py          # Streamlit SEO analyzer
├── Tkinter.py                # Desktop SEO analyzer
└── Tkinter-(2).py            # Desktop calculator
```

### Features

#### 📊 Streamlit CSV Uploader (Streamlit.py)
- Upload CSV files from your computer
- Interactive table display
- Real-time data visualization
- Data preview functionality

**Run:**
```bash
streamlit run Streamlit.py
```

#### 🔍 Streamlit SEO Analyzer (Streamlit_Seo.py)
- Analyze page title (length, keyword presence)
- Extract meta descriptions
- Count and analyze H1 tags
- Match keywords in content
- Real-time analysis via URL

**Run:**
```bash
streamlit run Streamlit_Seo.py
```

#### 🖥️ Tkinter SEO Analyzer (Tkinter.py)
- Desktop GUI for comprehensive SEO analysis
- Title length optimization
- Meta description evaluation
- Canonical tag detection
- Word count analysis (350+ words recommended)
- Image alt text verification
- Keyword frequency counter
- HTTP status checking

**Run:**
```bash
python Tkinter.py
```

#### 🧮 Tkinter Calculator (Tkinter-(2).py)
- Basic arithmetic operations
- User-friendly desktop interface
- Input validation
- Division by zero protection
- Real-time result display

**Run:**
```bash
python Tkinter-(2).py
```

### SEO Metrics
- **Title**: 50-60 characters (optimal)
- **Meta Description**: 120-160 characters
- **H1 Tags**: 1 per page (recommended)
- **Word Count**: 350+ words (minimum)
- **Images**: Alt text validation

---

## Project 2: Flight Analytics Dashboard (Bokeh)

### Overview
Interactive web-based dashboard for analyzing flight data with multi-tab interface, real-time filtering, and statistical analysis.

### Files
```
├── main.py              # Main dashboard entry point
├── hist.py              # Histogram tab
├── table.py             # Statistics table tab
├── route.py             # Routes analysis tab
├── Server.py            # Bokeh server example
├── Slider.py            # Interactive slider demo
├── Tabs.py              # Tab navigation example
├── TapTool.py           # Click interaction demo
└── models.py            # Hover tool example
```

### Features

#### 📈 Histogram Tab
- Flight delay distribution visualization
- Filter airlines via checkboxes
- Adjust bin width (1-60 minutes slider)
- Customize delay range (-60 to 180 minutes)
- Hover tooltips with detailed info
- Color-coded by airline
- Toggle airline visibility via legend

#### 📊 Delay Summary Table
- Statistical summary by airline
- Number of flights, mean delay, standard deviation
- Min, max, and quartile values (25%, 50%, 75%)
- Sortable and searchable table
- Auto-fitting columns

#### ✈️ Routes Tab
- Scatter plot of flight delays
- Dropdown selectors for origin/destination
- Dynamic visualization per route
- Shows airlines on selected route
- Hover information with exact delays

#### 🎛️ Interactive Components
- Real-time filtering
- Zoom, pan, reset tools
- Save chart functionality
- Responsive layout

### Data Requirements
**Ensure flights.csv exists with columns:**
```
name          - Airline name
arr_delay     - Arrival delay (minutes)
origin        - Origin airport code
dest          - Destination airport code
count         - Number of flights
```

### Run Dashboard
```bash
bokeh serve main.py
# Opens at http://localhost:5006/main
```

### Customization
- Change colors: Modify Bokeh palettes
- Adjust plot size: Modify width/height parameters
- Add new airlines: Include in CSV data
- Add new tabs: Create module and import in main.py

---

## Project 3: EPA Fuel Economy Dashboard (Dash)

### Overview
Advanced interactive dashboard for analyzing vehicle fuel efficiency with filtering, visualization, and data table with selection capabilities.

### Files
```
├── main_.py                      # Advanced Dash dashboard (recommended)
└── main-(2).py                   # Simple Dash dashboard
```

### Features

#### Simple Dashboard (main-(2).py)
- Fuel cost distribution histogram
- Color-coded by vehicle class
- 40 bins for detailed analysis
- Minimal interface for quick insights

#### Advanced Dashboard (main_.py) ⭐ RECOMMENDED

**Filters:**
- Year range slider with custom marks
- Multi-select transmission dropdown
- Reset button to clear filters
- Real-time data updates

**Visualizations:**
- Fuel cost histogram (color by class)
- Engine size vs fuel cost scatter plot
- Interactive hover tooltips
- Click and drag point selection

**Data Table:**
- Paginated display (10 rows/page)
- Native sorting on any column
- Native inline filtering
- Responsive layout
- Shows selected vehicles or first 10 rows

### Data Requirements
**Ensure EPA_fuel_economy_summary.csv exists with columns:**
```
year           - Model year (integer)
make           - Vehicle manufacturer
model          - Model name
transmission   - Transmission type
drive          - Drive type (FWD, RWD, AWD)
class_summary  - Vehicle class (Sedan, SUV, etc.)
cylinders      - Number of cylinders
displ          - Engine displacement (liters)
fuelCost08     - Annual fuel cost (USD)
```

### Run Dashboard
```bash
# Advanced (recommended)
python main_.py
# Navigate to http://localhost:8050

# Simple version
python main-(2).py
```

### Interactive Features

**Scatter Plot Selection:**
1. Click and drag to select points
2. Selected points highlight
3. Table updates to show selection
4. Count displays number selected

**Filtering:**
1. Adjust year range
2. Select transmission types
3. Charts/table update instantly

**Reset:**
- Click "Reset" to clear all filters
- Returns to default view

### Comparison Table

| Feature | Simple | Advanced |
|---------|--------|----------|
| Fuel cost histogram | ✅ | ✅ |
| Year filtering | ❌ | ✅ |
| Transmission filtering | ❌ | ✅ |
| Scatter plot | ❌ | ✅ |
| Data table | ❌ | ✅ |
| Point selection | ❌ | ✅ |
| Reset button | ❌ | ✅ |
| Bootstrap styling | ❌ | ✅ |

---

## Project 4: Streamlit Examples Library

### Overview
Comprehensive learning resource with 9 practical examples demonstrating Streamlit's core features and best practices.

### Files
```
├── Request.py              # GitHub API integration
├── Session_state.py        # State management
├── Layout.py               # Page layout & navigation
├── Form.py                 # Form handling
├── Show_tables.py          # Table display
├── main-(3).py             # Basic input/output
├── Show_Chart.py           # Chart visualization
├── Read_Show_csvfile.py    # File upload
└── Cache_data.py           # Data caching
```

### Examples

#### 1. **Request.py** - API Integration
- Fetch data from GitHub API
- User input validation
- Error handling
- Display API response

```bash
streamlit run Request.py
```

#### 2. **Session_state.py** - State Management
- Maintain state across interactions
- Counter application
- State initialization pattern

```bash
streamlit run Session_state.py
```

#### 3. **Layout.py** - Page Structure
- Sidebar navigation
- Multi-column layouts
- Tabbed content
- Responsive design

```bash
streamlit run Layout.py
```

#### 4. **Form.py** - Form Handling
- Collect structured input
- Form submission
- Input validation
- Grouped inputs

```bash
streamlit run Form.py
```

#### 5. **Show_tables.py** - Table Display
- DataFrame vs Table widgets
- Conditional rendering
- Compare presentation methods

```bash
streamlit run Show_tables.py
```

#### 6. **main-(3).py** - Basic Input/Output
- Text and number inputs
- Input validation
- Formatted output

```bash
streamlit run main-(3).py
```

#### 7. **Show_Chart.py** - Data Visualization
- Line, bar, area charts
- Dynamic chart selection
- Chart type switching

```bash
streamlit run Show_Chart.py
```

#### 8. **Read_Show_csvfile.py** - File Upload
- CSV file uploader
- File validation
- Data preview

```bash
streamlit run Read_Show_csvfile.py
```

#### 9. **Cache_data.py** - Performance Optimization
- @st.cache_data decorator
- Caching expensive operations
- Performance improvement

```bash
streamlit run Cache_data.py
```

### Learning Path
1. `main-(3).py` - Start with basics
2. `Session_state.py` - Learn state management
3. `Layout.py` - Master page structure
4. `Read_Show_csvfile.py` - File operations
5. `Show_Chart.py` - Data visualization
6. `Show_tables.py` - Table display
7. `Form.py` - Input collection
8. `Request.py` - API integration
9. `Cache_data.py` - Performance optimization

### Best Practices Demonstrated

**Input Validation:**
```python
age = st.number_input("Age", min_value=0, max_value=120)
```

**Error Handling:**
```python
if response.status_code == 200:
    st.write(data)
else:
    st.error("Failed to fetch data")
```

**State Management:**
```python
if "key" not in st.session_state:
    st.session_state.key = default_value
```

**Performance Optimization:**
```python
@st.cache_data
def expensive_function():
    return result
```

---

## 🛠️ Technologies

### Web Frameworks
- **Streamlit** (1.x) - Rapid data app development
- **Dash** (2.x) - Enterprise-grade analytics dashboards
- **Bokeh** (1.x) - Interactive visualization library

### Desktop UI
- **Tkinter** (0.1.0) - Python's standard GUI toolkit

### Data Processing
- **Pandas** (3.0.3) - Data manipulation and analysis
- **NumPy** - Numerical computing
- **BeautifulSoup4** (4.14.3) - HTML/XML parsing

### Visualization
- **Plotly** - Interactive charts
- **Bokeh** - Interactive visualization

### Utilities
- **Requests** (2.34.2) - HTTP library
- **Dash Bootstrap Components** - CSS styling

---

## Running Applications

### Quick Reference

```bash
# STREAMLIT WEB APPS (http://localhost:8501)
streamlit run Streamlit.py              # CSV viewer
streamlit run Streamlit_Seo.py          # SEO analyzer (web)
streamlit run Request.py                # GitHub API example
streamlit run Session_state.py          # State management
streamlit run Layout.py                 # Page layout
streamlit run Form.py                   # Forms example
streamlit run Show_tables.py            # Table display
streamlit run main-(3).py               # Basic input/output
streamlit run Show_Chart.py             # Charts example
streamlit run Read_Show_csvfile.py      # File upload
streamlit run Cache_data.py             # Caching example

# TKINTER DESKTOP APPS
python Tkinter.py                       # SEO analyzer (desktop)
python Tkinter-(2).py                   # Calculator

# BOKEH DASHBOARD (http://localhost:5006)
bokeh serve main.py                     # Flight analytics

# DASH DASHBOARD (http://localhost:8050)
python main_.py                         # EPA fuel economy (advanced)
python main-(2).py                      # EPA fuel economy (simple)
```

### Running on Different Ports

**Streamlit:**
```bash
streamlit run app.py --server.port 8502
```

**Bokeh:**
```bash
bokeh serve main.py --port 5007
```

**Dash:**
```python
app.run(port=8051, debug=True)
```

---

## 📚 Documentation

### Project-Specific Documentation

Each project has detailed documentation covering:
- Features and components
- Installation and setup
- Usage examples
- Troubleshooting
- Customization options

### Key Concepts

#### Streamlit
- Reruns entire script on interaction
- Use `st.session_state` for persistence
- Use `@st.cache_data` for performance
- Form submission batches inputs

#### Bokeh
- WebSocket-based communication
- Efficient ColumnDataSource handling
- Interactive tools: Hover, Pan, Zoom, Tap
- CustomJS callbacks for advanced interactions

#### Dash
- Callback-based reactivity
- Component properties drive updates
- Multi-output callbacks
- Pattern-matching callbacks

#### Tkinter
- Event-driven programming
- Widget hierarchy and geometry management
- StringVar, IntVar for state binding
- Error dialogs and messageboxes

---

## 🔧 Troubleshooting

### General Issues

#### Port Already in Use
```bash
# Streamlit - use different port
streamlit run app.py --server.port 8502

# Bokeh
bokeh serve main.py --port 5007

# Dash - modify code
app.run(port=8051)
```

#### Missing Dependencies
```bash
pip install --upgrade -r requirement.txt
```

#### Virtual Environment Issues
```bash
# Deactivate
deactivate

# Delete and recreate
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirement.txt
```

### Streamlit Specific

**App not updating:**
- Use `st.session_state` to maintain values
- Use `@st.cache_data` for expensive operations

**File upload not working:**
- Check file type matches validator
- Verify file not corrupted
- Check file size

**API timeout:**
- Verify internet connection
- Check API endpoint accessibility
- Increase timeout value

### Bokeh Specific

**"File not found: flights.csv"**
- Ensure CSV in same directory as main.py
- Verify column names: name, arr_delay, origin, dest

**Interactive tools not working:**
- Check browser console (F12) for errors
- Verify Bokeh version compatibility

**Performance issues:**
- Filter data before visualization
- Reduce bin count
- Use data sampling

### Dash Specific

**"File not found: EPA_fuel_economy_summary.csv"**
- Verify CSV in same directory as Python script
- Check file name spelling (case-sensitive)

**Data not updating after filter:**
- Verify column names match exactly
- Check data types (year should be int)
- Ensure no null values in filter columns

**Scatter plot selection not working:**
- Use main_.py (not main-(2).py)
- Try clicking and dragging on data points
- Check browser console for errors

### Tkinter Specific

**Window not opening:**
- Verify display server available (Linux with X11)
- Check no other Tkinter windows blocking

**Network requests failing:**
- Check internet connection
- Verify URL accessibility
- Check firewall settings

---

## 💡 Tips & Tricks

### Streamlit

**Display multiple charts:**
```python
col1, col2 = st.columns(2)
with col1:
    st.line_chart(data1)
with col2:
    st.bar_chart(data2)
```

**Add loading indicator:**
```python
with st.spinner("Loading..."):
    result = expensive_operation()
st.success("Done!")
```

**Add progress bar:**
```python
progress_bar = st.progress(0)
for i in range(100):
    progress_bar.progress(i + 1)
```

### Bokeh

**Add custom tooltips:**
```python
hover = HoverTool(tooltips=[
    ("Airline", "@name"),
    ("Delay", "@arr_delay"),
    ("Count", "@count")
])
```

**Change theme:**
```python
p.background_fill_color = "#f0f0f0"
p.grid.grid_line_color = "white"
```

### Dash

**Add loading state:**
```python
dcc.Loading(
    id="loading",
    type="circle",
    children=[dcc.Graph(id="chart")]
)
```

**Add tooltips to chart:**
```python
hovertemplate="<b>%{x}</b><br>Value: %{y}<extra></extra>"
```

---

## 📊 Data Requirements Summary

| Project | File | Required Columns |
|---------|------|------------------|
| Bokeh | flights.csv | name, arr_delay, origin, dest |
| Dash | EPA_fuel_economy_summary.csv | year, make, model, transmission, drive, class_summary, cylinders, displ, fuelCost08 |
| Streamlit CSV | Any CSV | Any (user uploads) |
| Streamlit SEO | None (URL input) | N/A |

---

## 🚀 Real-World Applications

### SEO Tools
- Website optimization analysis
- Batch SEO audits
- Content optimization
- Competitive analysis

### Flight Analytics
- Airline performance monitoring
- Route optimization
- Delay analysis and prediction
- Operational dashboards

### Fuel Economy Dashboard
- Vehicle purchase research
- Fleet management
- Environmental impact assessment
- Policy research

### Streamlit Examples
- Building prototypes quickly
- Learning Streamlit
- Creating internal tools
- Data apps foundation

---

## 🎓 Learning Resources

### Official Documentation
- [Streamlit Docs](https://docs.streamlit.io/)
- [Dash Docs](https://dash.plotly.com/)
- [Bokeh Docs](https://docs.bokeh.org/)
- [Tkinter Docs](https://docs.python.org/3/library/tkinter.html)

### Communities
- [Streamlit Community](https://discuss.streamlit.io/)
- [Plotly Community](https://community.plotly.com/)
- [Bokeh Discussions](https://discourse.bokeh.org/)

---

## 📝 License

This project is open source and available for educational and professional use.

---

## 👨‍💻 Author Notes

This comprehensive suite demonstrates that building data-driven applications with Python is accessible and powerful. Whether you need:
- Quick data exploration (Streamlit Examples)
- SEO analysis (SEO Tools)
- Interactive dashboards (Bokeh, Dash)
- Desktop utilities (Tkinter)

...this suite provides production-ready examples and patterns.

---

## ✅ Verification Checklist

Before deploying to production:

- [ ] All CSV files in correct location
- [ ] Required columns match exactly
- [ ] Python 3.7+ installed
- [ ] Virtual environment created
- [ ] All dependencies installed (`pip list`)
- [ ] Run each app locally to verify
- [ ] Browser compatibility tested
- [ ] Network connectivity verified (for API apps)
- [ ] Error handling tested with invalid inputs
- [ ] Performance tested with full dataset

---

## 📞 Support

For issues or questions:
1. Check [Troubleshooting](#troubleshooting) section
2. Review project-specific documentation
3. Check official framework documentation
4. Review browser console for errors (F12)

---

**Version:** 1.0  
**Last Updated:** December 2026  
**Status:** Production Ready ✅
