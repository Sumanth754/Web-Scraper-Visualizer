# Web Scraper and Data Visualizer

This project is a simple web application that scrapes the top headlines from the BBC News homepage, processes the text to find the most common words, and displays the result as a bar chart.

## Technology Stack

-   **Backend:** Python, Flask, Requests, Beautiful Soup
-   **Frontend:** HTML, CSS, JavaScript, Chart.js

## How to Run This Project

Follow these steps to get the application running on your local machine.

### Prerequisites

-   You must have Python installed on your computer. You can download it from [python.org](https://www.python.org/downloads/).

### Step 1: Navigate to the Project Directory

Open your command prompt or terminal and navigate to this project's folder:

```sh
cd C:\Users\sumanth\Downloads\WebScraperVisualizer
```

### Step 2: Create a Virtual Environment

It's a best practice to create a virtual environment to keep the project's dependencies separate. Run the following command:

```sh
python -m venv venv
```

This will create a new folder named `venv` in the project directory.

### Step 3: Activate the Virtual Environment

Now, activate the virtual environment you just created:

```sh
venv\Scripts\activate
```

Your terminal prompt should now show `(venv)` at the beginning, indicating that the virtual environment is active.

### Step 4: Install the Required Libraries

Install all the necessary Python libraries using the `requirements.txt` file.

```sh
pip install -r requirements.txt
```

### Step 5: Run the Application

You are now ready to run the Flask web server:

```sh
python app.py
```

You should see output indicating that the server is running, including a line like this:

```
 * Running on http://127.0.0.1:5000
```

### Step 6: View the Application

Open your web browser and go to the following address:

[http://127.0.0.1:5000](http://127.0.0.1:5000)

You should see the web page. Click the "Scrape and Visualize" button to see the application in action!

### To Stop the Application

To stop the web server, go back to your terminal and press `Ctrl + C`.
