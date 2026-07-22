
# ============================================================================
#  LangChain Product Agent  —  WRITE YOUR SOLUTION IN THIS FILE (solution.py)
#  Full task + grading:  README.md  (same folder)
#
#  * All libraries are already installed — do NOT run pip install.
#  * The grader tests your four tools DIRECTLY (no Gemini key / internet needed),
#    so an invalid or missing key never costs you marks.
#  * Keep main() UNDER the __main__ guard (below) — the grader imports this file.
# ============================================================================

import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")
# ── 1. Products catalogue  (laptop, smartphone, headphones) ──────────────────
#     each with: price, brand, details      (see README for the exact values)
products = {
    "laptop":{
        "product":"Laptop",
        "price":65000,
        "brand":"Dell",
        "details":"16 GB RAM and 512 GB SSD"
    },
    "smartphone":{
        "product":"Smartphone",
        "price":30000,
        "brand":"Samsung",
        "details":"5G phone with 128 GB storage"
    },
    "headphones":{
        "product":"Headphones",
        "price":5000,
        "brand":"Sony",
        "details":"Wireless noise-cancelling headphones"
    }
}


# ── 2. The four @tool functions  (put @tool above each) ──────────────────────
#     get_product_price(product_name: str) -> float
#     get_product_details(product_name: str) -> str
#     calculate_discount(amount: float, discount_percentage: float) -> float
#     calculate_gst(amount: float, gst_percentage: float) -> float
#
#     👉 write them here:

@tool
def get_product_price(product_name:str):
    """
    Return the base price of product (0.0 if unknown)
    """
    return products[product_name.lower().strip()]["price"] if product_name.lower().strip() in products else 0.0

@tool
def get_product_details(product_name: str) -> str:
    """
    Return name, brand, price and details
    """
    key = product_name.lower().strip()

    if key not in products:
        return "Product not found"

    p = products[key]
    return (
        f"Product: {p['product']}, "
        f"Brand: {p['brand']}, "
        f"Price: {p['price']}, "
        f"Details: {p['details']}"
    )
@tool
def calculate_discount(amount:float,discount_percentage :float):
    """
    Amount after deducting the discount percentage,rounded to 2DP
    """
    discount=amount*discount_percentage/100
    final_price=amount-discount
    return round(final_price,2)
@tool
def calculate_gst(amount: float, gst_percentage: float) -> float:
    """
    Amount after adding GST, rounded to 2DP
    """
    if amount < 0 or gst_percentage < 0:
        return 0.0
    return round(amount + (amount * gst_percentage / 100), 2)
# ── 3. build_agent()  (Gemini model + create_agent with your four tools) ─────
tools=[
    get_product_price,
    get_product_details,
    calculate_discount,
    calculate_gst
]
def build_agent():
    model=ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite",temperature=0,api_key=api_key)
    agent=create_agent(model=model,tools=tools,system_prompt="""
    You are a agent for electronics shop who assist for three products laptop,smartphone,haedphones.Don't use any other data except given data.
    You are provided by 4 tools that are:
    1. get_product_price which gives the base price of product.
    2. get-product_details which gives details of product.
    3.calculate_discount which calculate the given discount and give you the final discounted price of product.
    4.calculate_gst which calculate the given gst and give the gst added price of product.
    You are allowed to use only these 4 tools.
    In question you will get discount and gst value use that value to pass in tools.Take the amount value from the product price 
    
    Example-> Give me laptop detail which discount price 10%
    Then you have to calculate like first calculate the discount price then give the product detail.
    """)
    return agent

# ── 4. main()  (interactive — must stay under the guard) ─────────────────────
def main():
    
    while True:
        question=input("Ask question: ")
        if question.lower().strip() in ['exit','stop']:
            break
        agent=build_agent()
        response=agent.invoke(
            {
                "messages":[{
                    "role":"user",
                    "content":question
                }]
            },
            config={"recursion_limit":20}
        )
        print(response["messages"][-1].content[0]["text"])

if __name__ == "__main__":
    main()




