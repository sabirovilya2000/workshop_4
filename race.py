import threading
from decimal import Decimal
from database import SessionLocal
from services import create_order
from models import User, Order

def buy(user_id, product_id, amount):
    session = SessionLocal()
    try:
        create_order(session, user_id, product_id, Decimal(amount))
        print("Покупка успешна")
    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        session.close()

def run_race():
    threads = []
    for _ in range(2):
        t = threading.Thread(target=buy, args=(1, 1, "80.00"))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    
    session = SessionLocal()
    user = session.get(User, 1)
    orders = session.query(Order).all()
    print(f"Баланс: {user.balance}, Заказов: {len(orders)}")
    if user.balance < 0 or len(orders) > 1:
        print("ИТОГ: КРАСНЫЙ (перерасход)")
    else:
        print("ИТОГ: ЗЕЛЕНЫЙ (все ок)")
    session.close()

if __name__ == "__main__":
    run_race()