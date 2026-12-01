# 🍽️ Restaurant Name Generator using LangChain

An AI-powered Restaurant Name Generator built using **Python, Streamlit, LangChain, and Groq LLM**. This application generates creative restaurant names and menu items based on the selected cuisine.

## 🚀 Features

- Generate creative restaurant names.
- Generate menu items based on cuisine.
- Powered by Groq LLM.
- Built using LangChain.
- Simple and interactive Streamlit interface.

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- LangChain Core
- LangChain Groq
- Groq API

## 📁 Project Structure

```text
Restaurant Name Generator LANGCHAIN/
│
├── venv/                   # Python virtual environment
│
├── main.py                 # Streamlit application
├── langchain_helper.py     # LangChain logic
├── secret_key.py           # API key configuration
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
│
└── __pycache__/            # Python cache files
```

## ⚙️ Installation and Setup

Follow these steps to run the project on your local machine.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd "Restaurant Name Generator LANGCHAIN"
```

### Step 2: Create a Virtual Environment

```bash
python3 -m venv venv
```

### Step 3: Activate Virtual Environment

For Ubuntu/Linux:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### Step 4: Upgrade pip

```bash
python -m pip install --upgrade pip
```

### Step 5: Install Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

### Step 6: Configure Groq API Key

Get your Groq API key from:

https://console.groq.com/keys

Configure your API key in `secret_key.py` according to the application's existing implementation.

**Important:** Never upload your actual API key to GitHub.

### Step 7: Run the Application

Execute the following command:

```bash
streamlit run main.py
```

The application will start locally.

Open your browser and visit:

```text
http://localhost:8501
```

## 📦 Requirements

The project uses the following main dependencies:

```text
streamlit
langchain
langchain-core
langchain-groq
langchain-classic
```

Install dependencies using:

```bash
pip install -r requirements.txt
```

## 🔄 Running the Project Again

Whenever you reopen the project, activate the virtual environment first:

```bash
cd "Restaurant Name Generator LANGCHAIN"

source venv/bin/activate

pip install -r requirements.txt

streamlit run main.py
```

## 📄 Generate requirements.txt

If you install additional Python packages, update the requirements file:

```bash
pip freeze > requirements.txt
```

## 🔐 Security

Add the following files and folders to `.gitignore`:

```gitignore
venv/
__pycache__/
*.pyc
.env
secret_key.py
```

Do not share your Groq API key publicly.

## 👨‍💻 Author

**Tejas Talole**

Python Developer | AI & ML Enthusiast | ERPNext/Frappe Developer

---

⭐ If you find this project useful, consider giving it a star on GitHub!