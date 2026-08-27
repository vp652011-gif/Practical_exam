# 💰 Bill Splitter App

Welcome to the **Bill Splitter App!** 🎉

This is a simple and beginner-friendly **Python project** 🐍 that helps you split a restaurant bill between multiple people.

You can enter the total bill 💵, number of people 👥, and tip percentage 💸. The program will automatically calculate the **tip amount**, **final bill**, and **amount each person should pay**.

---

## 🌟 Features

✨ **Simple and Easy to Use**

💵 Enter the total bill amount

👥 Enter the number of people

💸 Enter the tip percentage

🧮 Calculate the tip automatically

💰 Calculate the final bill

👤 Calculate the amount each person should pay

🔄 Calculate multiple bills using a `while` loop

❌ Check for invalid bill amounts

⚠️ Check for invalid tip amounts

🎯 Beginner-friendly Python code

---

## 🛠️ Technologies Used

🐍 **Programming Language:** Python

💻 **Project Type:** Beginner Console Application

📚 **Concepts Used:**

* 🔹 Variables
* 🔹 `input()`
* 🔹 `print()`
* 🔹 `if` statements
* 🔹 `while` loop
* 🔹 `continue`
* 🔹 Arithmetic operators
* 🔹 `int()`
* 🔹 `float()`
* 🔹 `.lower()`

---

## 🔄 How the Program Works

The program follows these simple steps:

### 1️⃣ Start the Program

The program displays:

```text
Welcome To The Bill Splitter App!
```

👋 This welcomes the user to the application.

### 2️⃣ Enter Bill Amount 💵

The user enters the total bill amount.

Example:

```text
Enter Total Bill Amount: 1000
```

If the amount is negative ❌, the program displays:

```text
Invalid Bill Amount
```

---

### 3️⃣ Enter Number of People 👥

The user enters the number of people sharing the bill.

Example:

```text
Enter The Number Of People: 4
```

If the number is less than `1`, the program asks for the number again ⚠️.

---

### 4️⃣ Enter Tip Percentage 💸

The user enters the tip percentage.

Available options:

```text
0 / 5 / 10 / 15 / 20
```

Example:

```text
Enter Tip Percentage (0/5/10/15/20): 10
```

---

### 5️⃣ Calculate Tip 🧮

The program calculates the tip using:

```python
tip_amount = (tip_percentage / 100) * total_bill_amount
```

For example:

💵 Bill = ₹1000
💸 Tip = 10%

Tip:

```text
₹100
```

---

### 6️⃣ Calculate Final Bill 💰

The final bill is calculated using:

```python
final_bill = total_bill_amount + tip_amount
```

Example:

```text
₹1000 + ₹100 = ₹1100
```

---

### 7️⃣ Split the Bill 👥

The final bill is divided by the number of people:

```python
per_person = final_bill / number_of_people
```

Example:

```text
₹1100 ÷ 4 = ₹275
```

So each person pays:

```text
Each Person Should Pay: ₹275
```

---

## 🔁 While Loop

The most important part of this project is the `while` loop.

The loop starts here:

```python
again = "y"

while again == "y":
```

🔄 This means the program will continue running while the value of `again` is `"y"`.

At the end of the program:

```python
again = input("You calculate another bill? (y/n): ").lower()
```

The user can choose:

```text
y = Calculate another bill 🔄

n = Exit the program 🚪
```

---

## 🧠 Example Run

```text
💰 Welcome To The Bill Splitter App!

Enter Total Bill Amount: 2000
Enter The Number Of People: 5
Enter Tip Percentage (0/5/10/15/20): 10

Tip Amount: 200.0
Final Bill: 2200.0
Each Person Should Pay: 440.0

You calculate another bill? (y/n): y
```

The program starts again 🔄:

```text
Enter Total Bill Amount: 1500
Enter The Number Of People: 3
Enter Tip Percentage (0/5/10/15/20): 5

Tip Amount: 75.0
Final Bill: 1575.0
Each Person Should Pay: 525.0

You calculate another bill? (y/n): n

Thank You! ❤️
```

---

## 📂 Project Structure

```text
📁 Bill-Splitter-App
│
├── 🐍 bill_splitter.py
│
└── 📖 README.md
```

---

## ▶️ How to Run

### Step 1️⃣

Install Python 🐍 on your computer.

### Step 2️⃣

Save your Python program as:

```text
bill_splitter.py
```

### Step 3️⃣

Open Terminal / Command Prompt 💻.

### Step 4️⃣

Run:

```bash
python bill_splitter.py
```

---

## 🎯 Learning Objectives

By making this project, you can learn:

🐍 Python basics

🔢 Numbers and calculations

⌨️ Taking user input

🤔 Decision making using `if`

🔄 Repeating code using `while`

⛔ Using `continue`

🧮 Mathematical calculations

👥 Working with multiple users

---

## 🚀 Future Improvements

You can make this project even better! 🔥

* 💎 Add more tip options
* ⚠️ Validate all user inputs
* 💰 Display currency symbols
* 🎨 Add a better console interface
* 📊 Show a complete bill summary
* 🔢 Round the amount to 2 decimal places
* 🧾 Generate a bill receipt
* 👥 Allow different amounts for different people
* 🔐 Handle invalid text input
* 🌐 Create a GUI version

---

## ❤️ Conclusion

The **Bill Splitter App** is a great beginner Python project.

It demonstrates important programming concepts such as:

**Input ➡️ Validation ➡️ Calculation ➡️ Output ➡️ Loop 🔄**

This project is simple, useful, and easy to understand. 🎉🐍

### ⭐ Thank You for Using the Bill Splitter App! ⭐

**Happy Coding! 👨‍💻🔥**
