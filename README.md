# 🧮 SmartCalc360 – Python CLI Calculator

SmartCalc360 is a **command-line calculator application built with Python**.  
It supports **basic, intermediate, and advanced mathematical operations** using a clean and interactive CLI interface powered by `argparse`.

This project demonstrates **Python fundamentals, CLI tool design, and modular coding**, making it ideal for learning and portfolio use.

---

## 🚀 Features

- Command-line based calculator
- Simple and interactive user input
- Supports multiple mathematical operations
- Safe expression evaluation using regex validation
- Beginner-friendly and well-structured code

---

## 📌 Supported Operations

| Command | Description |
|------|------------|
| `add` | Add two numbers |
| `subtract` | Subtract two numbers |
| `multiply` | Multiply two numbers |
| `division` | Divide two numbers |
| `floor division` | Floor division |
| `modulus` | Modulus (remainder) |
| `square` | Square of a number |
| `cubic` | Cube of a number |
| `factorial` | Factorial of a number |
| `fibonacci` | Fibonacci sequence |
| `table` | Multiplication table |
| `expression` | Evaluate mathematical expressions |

---

## 🛠️ Technologies Used

- Python 3
- argparse (CLI argument parsing)
- re (regular expressions)

---

## 📂 Project Structure

SmartCalc360/
│
├── calcu.py # Main calculator script
├── README.md # Project documentation

yaml
Copy code

---

## ⚙️ Installation & Usage

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/SmartCalc360-Calculator.git
cd SmartCalc360-Calculator
2️⃣ Run the Calculator
bash
Copy code
python calcu.py <command>
🧪 Usage Examples
Addition
bash
Copy code
python calcu.py add
Factorial
bash
Copy code
python calcu.py factorial
Fibonacci
bash
Copy code
python calcu.py fibonacci
Expression Evaluation
bash
Copy code
python calcu.py expression
Example input:

scss
Copy code
(5 + 3) * 2
🔐 Expression Safety
Expressions are validated using regular expressions to ensure only:

Numbers

Mathematical operators

Parentheses

This prevents unsafe code execution.

🎯 Learning Outcomes
Python functions and modular code

Command-line interface (CLI) development

Argument parsing with argparse

Input validation and error handling

Writing clean and maintainable code

📈 Future Improvements
Add unit tests

Improve error handling

Package as a standalone CLI tool

Add more advanced math operations

👨‍💻 Author
Sameer Khan

Email 
samglobalsolutions.official@gmail.com

Python Automation & CLI Tools Developer

📜 License
This project is open-source and free to use for learning and educational purposes.
