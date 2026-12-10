# PayPilot Agent – AI Shopping & Merchant Growth Assistant

## About this project

PayPilot Agent is a prototype AI-powered commerce application built with Python and Streamlit.
It provides a conversational shopping assistant and a merchant analytics copilot.
I built the customer shopping workflow, product discovery and ranking integration, cart management, simulated checkout, and merchant analytics interface.
The application uses an optional OpenAI model for intent extraction, with a deterministic fallback when the API is unavailable.
One challenging problem was connecting multiple agent steps while keeping checkout safe and requiring explicit user confirmation before simulated payment.
I also worked on improving multi-item cart checkout and the example shopping prompt interaction.
This project uses synthetic demonstration commerce data and does not process real payments.
Next, I would improve evaluation coverage, recommendation quality, error handling, and support for real commerce integrations.

## Project Overview

PayPilot Agent demonstrates how AI-assisted workflows can support two sides of an online commerce platform:

- **Customer Shopping Agent:** Understands shopping requests, searches a product catalog, ranks matching products, explains recommendations, and supports cart and checkout workflows.
- **Merchant Growth Copilot:** Displays commerce metrics and helps merchants explore sales, conversion, and payment-related trends using database-backed analytics.

The application is a learning and demonstration prototype, not a production payment platform.

## Live Demo

- **Streamlit application:** https://paypilot-agent-bjv3cmowrx7jkvdm3ryyff.streamlit.app/
- **GitHub repository:** https://github.com/Nandini443/PAYPILOT-AGENT

## Key Features

### 1. Customer Shopping Agent

- Accepts natural-language shopping requests.
- Extracts requirements such as product category, budget, and preferences.
- Searches the SQLite product catalog.
- Ranks products and displays recommendation scores and matching reasons.
- Supports product comparison.
- Allows users to add multiple products to a cart.
- Calculates cart totals.
- Prepares orders and simulated payment sessions.
- Requires explicit user confirmation before completing simulated checkout.

### 2. Merchant Growth Copilot

- Displays commerce KPIs and visual analytics.
- Explores revenue, conversion, average order value, and payment performance.
- Identifies potential growth opportunities from available demonstration data.
- Supports natural-language questions about merchant analytics.
- Uses database-derived information for analytical responses.

### 3. AI and Automation

- Optional OpenAI integration for shopping intent extraction.
- Deterministic intent extraction fallback when the API is unavailable.
- Agent planner for organising workflow steps.
- Tool-based product search, ranking, cart, order, payment, and analytics operations.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming language | Python |
| Frontend | Streamlit |
| Backend API | FastAPI |
| AI integration | OpenAI API (optional) |
| Fallback processing | Deterministic Python-based intent extraction |
| Database | SQLite |
| Data processing | Pandas |
| Visualisation | Plotly |
| Data validation | Pydantic |
| Testing | Pytest |

## Application Workflow

### Customer workflow

1. The customer enters a shopping request.
2. The intent extraction component identifies shopping requirements.
3. The product tools search the catalog.
4. Matching products are ranked and presented.
5. The customer adds products to the cart.
6. The application calculates the order total.
7. A simulated payment session is prepared.
8. The customer explicitly confirms the simulated payment.
9. The application displays the transaction result.

### Merchant workflow

1. The merchant opens the dashboard.
2. The application retrieves commerce data from SQLite.
3. Analytics tools calculate relevant metrics.
4. The dashboard displays visual summaries.
5. The merchant asks a question about business performance.
6. The copilot provides a response based on available analytics data.

## Project Structure

```text
PAYPILOT-AGENT/
│
├── agents/
│   ├── customer_agent.py
│   ├── merchant_agent.py
│   ├── planner.py
│   └── state.py
│
├── ai/
│   ├── agent.py
│   ├── fallback.py
│   ├── llm_client.py
│   └── prompts.py
│
├── app/
│   ├── streamlit_app.py
│   ├── customer_ui.py
│   ├── merchant_ui.py
│   └── components/
│
├── backend/
│   ├── main.py
│   └── api/
│
├── database/
│   ├── database.py
│   └── seed.py
│
├── tools/
│   ├── product_tools.py
│   ├── cart_tools.py
│   ├── order_tools.py
│   ├── payment_tools.py
│   └── analytics_tools.py
│
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Nandini443/PAYPILOT-AGENT.git
cd PAYPILOT-AGENT
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

For Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

```env
OPENAI_API_KEY=your-api-key
OPENAI_MODEL=gpt-4o-mini
```

The OpenAI integration is optional. Without an available API key, the application uses its deterministic fallback for shopping intent extraction.

Never commit `.env` or API keys to GitHub.

### 5. Start the application

```bash
streamlit run app/streamlit_app.py
```

Open the local application at:

```text
http://localhost:8501
```

### 6. Run the FastAPI backend (optional)

```bash
uvicorn backend.main:app --reload --port 8000
```

API documentation:

```text
http://localhost:8000/docs
```

## Evaluation and Testing

The project includes automated tests for customer-agent workflows, merchant-agent workflows, and cart/checkout behaviour.

Run the tests using:

```bash
python -m pytest tests/ -v
```

### Evaluation scenarios

The following scenarios can be used to evaluate the application with different inputs.

| Test scenario | Input | Expected behaviour |
|---|---|---|
| Product discovery | Wireless headphones under ₹5,000 | Return matching product recommendations |
| Different budget | Laptop under ₹60,000 | Search using the requested budget |
| Product comparison | Compare recommended products | Display comparable product details |
| Multi-item cart | Add two different products | Preserve both items in the cart |
| Cart checkout | Proceed with multiple products | Prepare an order containing all cart items |
| Payment confirmation | Confirm simulated payment | Display the simulated transaction result |
| Merchant analytics | Ask about conversion trends | Return an analytics-based response |

**Evaluation status:** These are test scenarios and expected behaviours, not a claim of measured accuracy. Actual test results should be recorded after running the test suite and manually checking the live application.

### Results to record

After running the tests, update this table with your actual results.

| Measurement | Result |
|---|---|
| Automated tests passed | Fill after running pytest |
| Automated tests failed | Fill after running pytest |
| Product discovery scenarios passed | Fill after manual testing |
| Multi-item checkout scenarios passed | Fill after manual testing |
| Merchant analytics scenarios passed | Fill after manual testing |

## Limitations and Future Improvements

### Current limitations

- The application uses synthetic demonstration commerce data rather than live merchant transactions.
- Payments are simulated; no real money is transferred.
- Recommendation quality depends on the available product catalog and intent extraction.
- The deterministic fallback may not understand every complex or ambiguous shopping request.
- Merchant analytics are limited to the available demonstration dataset.
- The application has not been validated for production-scale traffic or real payment processing.

### Future improvements

- Evaluate recommendations against a larger, manually labelled test dataset.
- Improve intent extraction for ambiguous and multi-condition requests.
- Add more automated tests for edge cases and failed transactions.
- Integrate secure, real commerce APIs in a controlled environment.
- Improve monitoring, logging, and deployment reliability.

## AI Tool Usage Disclosure

AI tools were used during development and improvement of this project.

- **ChatGPT:** Used for technical explanations, debugging assistance, code review, implementation guidance, and README preparation.
- **OpenAI API:** Optional application integration for shopping intent extraction and merchant response generation when configured.

The application also contains Python-based deterministic fallback logic. AI-generated suggestions were reviewed and incorporated into the project during development.

## Safety Notice

PayPilot Agent is a demonstration project. It does not collect real card details, CVVs, banking passwords, or other payment credentials. All checkout and payment operations are simulated.

## Author

**Naga Nandini Papisetti**

GitHub: https://github.com/Nandini443

