# ShopMate AI – LangChain Product Assistant Agent 🛒🤖

An intelligent, tool-calling AI agent built with **LangChain** and **Google Gemini** that acts as a virtual assistant for an electronics shop. It answers product queries by fetching prices and details, and performs real-time **discount** and **GST** calculations using four custom tools.

---

## 📌 Overview

**ShopMate AI** is a tool-augmented AI agent designed to assist customers of an electronics shop dealing in three products — **Laptop, Smartphone, and Headphones**. The agent uses a set of custom-built tools to answer questions accurately and is strictly restricted to the given product catalogue, preventing hallucinated or out-of-scope answers.

This project demonstrates how to build a **reliable, tool-calling AI agent** using LangChain's `create_agent` with a well-defined system prompt and function tools.

---

## ✨ Features

- 🛒 **Product Price Lookup** – Fetches the base price of any available product.
- 📋 **Product Details** – Returns the name, brand, price, and specifications.
- 💰 **Discount Calculator** – Computes the final price after applying a discount percentage.
- 🧾 **GST Calculator** – Calculates the total price after adding GST.
- 🔒 **Restricted Scope** – The agent only uses the provided tools and product data (no hallucination).
- ⚡ **Powered by Google Gemini** – Fast and accurate natural language understanding.

---

## 🛠️ Tech Stack

- **Python**
- **LangChain** – For building the agent and tools.
- **LangChain Google GenAI** – For LLM integration.
- **Google Gemini** – The language model.
- **python-dotenv** – For managing API keys.

---

## 🧰 Custom Tools

| Tool | Description |
|------|-------------|
| `get_product_price(product_name)` | Returns the base price of the product (0.0 if unknown). |
| `get_product_details(product_name)` | Returns the product name, brand, price, and details. |
| `calculate_discount(amount, discount_percentage)` | Returns the amount after deducting the discount (rounded to 2 decimals). |
| `calculate_gst(amount, gst_percentage)` | Returns the amount after adding GST (rounded to 2 decimals). |

---

## 📦 Product Catalogue

| Product | Brand | Price (₹) | Details |
|---------|-------|-----------|---------|
| Laptop | Dell | 65,000 | 16 GB RAM and 512 GB SSD |
| Smartphone | Samsung | 30,000 | 5G phone with 128 GB storage |
| Headphones | Sony | 5,000 | Wireless noise-cancelling headphones |

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd shopmate-ai
```

### 2. Install Dependencies
```bash
pip install python-dotenv langchain langchain-google-genai
```

### 3. Set Up Environment Variables
Create a `.env` file in the root directory and add your Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

### 4. Run the Application
```bash
python solution.py
```

Then ask questions when prompted (type `exit` or `stop` to quit):
```
Ask question: Give me laptop details with a 10% discount
```

---

## 📝 Example Queries

- `What is the price of a smartphone?`
- `Give me the details of the headphones.`
- `Calculate the price of a laptop after a 10% discount.`
- `What is the final price of a smartphone with 18% GST?`

---

## 🎯 Future Improvements

- Add more products to the catalogue.
- Support combined discount and GST calculations in a single query.
- Add a web interface using Streamlit or Gradio.
- Integrate order placement and cart features.

---

## 👤 Author

**Lakshya Garg**  
Software Engineer

---

⭐ If you found this project helpful, feel free to star the repository!
