import threading
from decimal import Decimal
from database import SessionLocal
from services import create_order
from models import User, Product, Order

def buy(user_id, product_id, amount):
    session = SessionLocal()
    try:
        create_order(session, user_id, product_id, Decimal(amount))
        print("Покупка успешна")
    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        session.close()

def run_race_stock():
    threads = []
    for uid in [1, 2]:
        t = threading.Thread(target=buy, args=(uid, 1, "50.00"))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    
    session = SessionLocal()
    product = session.get(Product, 1)
    orders = session.query(Order).all()
    print(f"Остаток: {product.stock}, Заказов: {len(orders)}")
    if product.stock < 0 or len(orders) > 1:
        print("ИТОГ: КРАСНЫЙ (перерасход остатка)")
    else:
        print("ИТОГ: ЗЕЛЕНЫЙ (все ок)")
    session.close()

if __name__ == "__main__":
    run_race_stock()