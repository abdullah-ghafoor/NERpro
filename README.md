# NERPro: Named Entity Recognition Platform

NERPro is an interactive NLP tool built with Python, spaCy, and Streamlit that allows you to perform Named Entity Recognition (NER) on custom text or uploaded PDF documents. It supports entity visualization, detailed tables, CSV export, and charts for entity distributions.Best use of it is educational purposes.

---
##  Features

 Extract text from PDF files  
 Perform Named Entity Recognition using `spaCy`  
 Visualize entities directly in the browser  
 View entity details in an interactive table  
 Export recognized entities to a downloadable CSV  
 Analyze entity distribution with bar charts  
 Use built-in demo text for quick testing

---
##  Tech Stack

- **Python 3.x**
- **spaCy (`en_core_web_sm`)**
- **Streamlit**
- **PyMuPDF (`fitz`)**
- **Pandas**
- **Matplotlib**

---

## 🔧 Installation

```bash
# Clone the repo
git clone https://github.com/abdullah-ghafoor/NERpro.git
cd NERpro

# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install required packages
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm

#Run the App

streamlit run app.py
```
Once running, open the Streamlit interface in your browser and start analyzing text or PDFs.

## Example Use Cases
Quick NLP analysis for research or presentations

Demo tool for learning spaCy

Lightweight NER platform for offline or local use

## Notes
Only English text is supported (en_core_web_sm model)

For better accuracy, you can swap in en_core_web_trf if available (transformer-based)

## License
This project is open-source under the MIT License.

