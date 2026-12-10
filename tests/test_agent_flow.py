import pytest
from agents.customer_agent import customer_agent
from agents.merchant_agent import merchant_agent
from agents.state import CustomerSessionState, MerchantSessionState

def test_customer_agent_end_to_end_flow():
    state = CustomerSessionState(session_id="test_cust_session")
    query = "I need wireless headphones under ₹5,000 with good battery life"
    
    # 1. Process Discovery Query
    res = customer_agent.process_shopping_query(query, state)
    assert len(res["recommended_products"]) > 0
    best_prod = res["best_match"]
    assert best_prod is not None
    assert best_prod["price"] <= 5000.0
    assert len(state.activity_log) >= 5

    # 2. Prepare Checkout (Cart + Order + Payment INITIATED)
    chk_res = customer_agent.prepare_checkout(best_prod["product_id"], state, payment_method="UPI")
    assert chk_res["success"] is True
    assert chk_res["requires_confirmation"] is True
    assert state.active_transaction["status"] == "INITIATED"

    # 3. Finalize Payment (Human approves)
    pay_res = customer_agent.finalize_payment(state, simulate_failure=False)
    assert pay_res["status"] == "SUCCESS"
    assert state.active_order["order_status"] == "COMPLETED"
    assert len(state.cart) == 0 # Cart cleared on purchase

def test_merchant_agent_query_flow():
    state = MerchantSessionState(session_id="test_merch_session")
    query = "Why did conversion drop this week?"
    
    res = merchant_agent.answer_query(query, state)
    assert "finding" in res
    assert "evidence" in res
    assert "recommendation" in res
    assert len(state.chat_history) == 1


def test_cart_checkout_includes_every_item():
    from agents.customer_agent import CustomerShoppingAgent

    class FakeOrders:
        def create_order(self, customer_id, items, amount):
            self.items = [dict(item) for item in items]
            self.amount = amount
            return {"order_id": "ORD-TEST-MULTI", "items": self.items, "amount": amount}

    class FakePayments:
        def initiate_payment(self, **kwargs):
            return {
                "transaction_id": "TXN-TEST-MULTI",
                "order_id": kwargs["order_id"],
                "amount": kwargs["amount"],
                "status": "INITIATED",
                "requires_human_confirmation": True
            }

    class FakePlanner:
        def create_checkout_plan(self, *args):
            return []

    fake_orders = FakeOrders()
    agent = CustomerShoppingAgent(
        o_tools=fake_orders,
        pay_tools=FakePayments(),
        planner=FakePlanner()
    )
    state = CustomerSessionState(session_id="multi_cart_test")
    state.cart = [
        {"product_id": "P-1", "product_name": "Headphones", "price": 2000.0, "quantity": 1, "subtotal": 2000.0},
        {"product_id": "P-2", "product_name": "Mouse", "price": 1000.0, "quantity": 2, "subtotal": 2000.0},
    ]

    result = agent.prepare_cart_checkout(state)

    assert result["success"] is True
    assert len(fake_orders.items) == 2
    assert {item["product_id"] for item in fake_orders.items} == {"P-1", "P-2"}
    assert result["cart_summary"]["total_payable"] == 4000.0
    assert state.active_transaction["status"] == "INITIATED"
    assert len(state.cart) == 2
