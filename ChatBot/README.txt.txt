Iron Lady AI Chatbot
=====================

Description:
------------
A simple AI-powered FAQ chatbot for answering questions about Iron Lady's leadership programs.

Features:
---------
- AI-powered chatbot using OpenAI (ChatGPT API)
- Answers questions like:
  - What programs does Iron Lady offer?
  - What is the program duration?
  - Is the program online or offline?
  - Are certificates provided?
  - Who are the mentors/coaches?
- Clean and interactive web interface
- Easy to customize or expand

Tech Stack:
-----------
- Python (Flask)
- HTML, CSS, JavaScript
- OpenAI GPT API (gpt-3.5-turbo)

How to Run:
-----------
1. Make sure Python 3 is installed

2. (Optional) Create and activate a virtual environment:
   - python -m venv venv
   - venv\Scripts\activate   (on Windows)

3. Install dependencies:
   - pip install flask openai

4. Add your OpenAI API key:
   - Open `app.py`
   - Replace `"your-api-key"` with your actual API key:
     openai.api_key = "your-api-key"

   Or use environment variable (preferred for security):
     - set OPENAI_API_KEY=your-api-key     (Windows CMD)
     - export OPENAI_API_KEY=your-api-key  (Linux/macOS)
     - In `app.py`, replace with:
       openai.api_key = os.getenv("OPENAI_API_KEY")

5. Run the app:
   - python app.py

6. Open your browser:
   - Go to http://127.0.0.1:5000

File Structure:
---------------
- app.py               --> Flask backend with OpenAI integration
- templates/index.html --> Frontend chatbot UI
- static/style.css     --> Styling for UI
- README.txt           --> This file

Customization:
--------------
- You can fine-tune how the chatbot responds by editing the system prompt in `app.py`
- You can style the chatbot UI by modifying `style.css`

Contact:
--------
bindukallesh@gmail.com
