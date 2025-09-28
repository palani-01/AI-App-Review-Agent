📱 Local App Review Response Agent
This is a Streamlit application designed to simulate an automated, on-brand customer service response system for mobile application reviews.

Key Feature: The responses are generated locally using deterministic Python logic based on the 1-5 star rating provided in the mock dataset, ensuring instant, predictable feedback without requiring any external APIs (like Gemini or OpenAI).

🚀 How to Run the Application
This project requires Python 3.x, Streamlit, and Pandas.

1. Setup Environment
Clone the repository and navigate into the folder:

git clone <repository-url>
cd ai-app-review-agent

Create and activate a virtual environment (recommended):

# Linux/macOS
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
.\venv\Scripts\activate

Install dependencies:
(Assuming you have a requirements.txt file with streamlit and pandas)

pip install -r requirements.txt

2. Generate Mock Data
The application requires a file named mock_reviews.csv. You must run the data setup script first.

python data_setup_reviews.py

(This script will create a mock_reviews.csv file with sample reviews, ratings, and app names.)

3. Start the App
Run the Streamlit application from the root directory:

streamlit run app.py

The application will open in your web browser, allowing you to select a review from the table and instantly generate the simulated customer service response.

📁 File Structure Overview
app.py: The main Streamlit application, containing the UI and the deterministic response logic.

data_setup_reviews.py: Script used to generate the necessary mock_reviews.csv file.

mock_reviews.csv: The mock dataset loaded by app.py. (Ignored by Git)

.gitignore: Specifies files and directories that Git should ignore (e.g., venv/, *.csv).