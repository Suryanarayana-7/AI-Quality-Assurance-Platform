# AI Quality Assurance Platform

An AI response evaluation platform built using Python
and Streamlit to assess chatbot response quality.

## Features

- Relevance evaluation using TF-IDF
- Reference answer similarity comparison
- Basic keyword-based safety checking
- Context similarity (groundedness baseline)
- Automated evaluation using multiple test cases
- Overall evaluation dashboard

## Technologies Used

- Python
- Streamlit
- Scikit-learn
- NumPy
- Pandas
- Pytest

## How to Run

1. Clone the repository.
2. Install dependencies:

   pip install -r requirements.txt

3. Run the application:

   streamlit run app.py

## Testing

Run automated tests:

   python -m pytest -v

## Limitations

This project uses baseline text similarity
and keyword-based safety checks.

It does not guarantee factual accuracy,
complete hallucination detection, or comprehensive
AI safety validation.

## Author

Surya Narayana