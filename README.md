# Study Buddy

An AI Learning Buddy built for HackVerse 2026 (JNCT, powered by MLH and Google Gemini), under the **Learning Buddy** theme.
It turns a student's notes into study material, in the language they choose.

https://hackversebhopalstuddybuddy-lnvjuvhaxqtumj2fcthk3t.streamlit.app/

## Features
- Study tools: Summary, Key Terms, Important Questions and Cheat Sheet
- Choose a study level: School, College or Exam revision
- Works in any language Gemini supports (tested in English, Hindi, Hinglish, French and Spanish)
- Interactive quiz: Gemini creates 5 multiple-choice questions, the student answers, and Gemini marks the answers with explanations
- Download any result as a text file
- Light and dark themes, with a clean tabbed interface
- Friendly error messages if the Gemini service is busy

## How Gemini is used
The app sends the user's notes, a task-specific instruction, the study level and the language to the Google Gemini API using the `google-genai` library, and shows the generated result. The quiz uses Gemini twice: once to write the questions and once to mark the answers.

## File structure
- app.py # Frontend: Streamlit interface (inputs, tabs, results)
- gemini_helper.py # Backend: calls the Gemini API and handles errors
- requirements.txt # Python libraries needed .streamlit/config.toml # Light and dark theme colours
README.md


## How to run
1. Install Python 3.
2. Install the libraries: `pip install -r requirements.txt`
3. Get a Gemini API key from Google AI Studio and save it as an environment variable named `GEMINI_API_KEY`. Never put the key in the code.
4. Start the app: `python -m streamlit run app.py`
5. Open `http://localhost:8501` in your browser.

## Limitations
- Needs an internet connection and depends on Gemini's availability.
- AI-generated answers can contain mistakes, so important facts should be checked.
- Accepts pasted text only.

## Future improvements
- PDF and image upload for notes
- A clickable quiz with automatic scoring
- Saving study history
- Hosting the app online

## Screenshots of User Interface
<img width="1920" height="1080" alt="Screenshot (27)" src="https://github.com/user-attachments/assets/d24a1421-3702-4af1-b088-515845fbd5af" />

<img width="1920" height="1080" alt="Screenshot (28)" src="https://github.com/user-attachments/assets/79fb34e0-8a37-4a53-8d1f-c7e8fdd88282" />

<img width="1920" height="1080" alt="Screenshot (29)" src="https://github.com/user-attachments/assets/4e77ef42-adec-4df7-8889-7ea7bc770756" />

<img width="1920" height="1080" alt="Screenshot (30)" src="https://github.com/user-attachments/assets/e8627d1c-78f2-4e2e-ae1b-822979db79c5" />

<img width="1920" height="1080" alt="Screenshot (31)" src="https://github.com/user-attachments/assets/fcafe495-d255-4a32-aa7e-a726bf405716" />

## Built by
Mansi Gour
BTech CSE 2nd year 
JNCT Bhopal
