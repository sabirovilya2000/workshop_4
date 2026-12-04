from decimal import Decimal
from sqlalchemy.orm import Session
from sqlalchemy import update
from models import User, Product, Order

def create_order(session: Session, user_id: int, product_id: int, amount: Decimal) -> Order:
    user = session.get(User, user_id)
    product = session.get(Product, product_id)
    
    if not user or not product:
        raise ValueError("Пользователь или товар не найден")
    if amount <= 0:
        raise ValueError("Сумма должна быть положительной")
    if user.balance < amount:
        raise ValueError("Недостаточно средств")
    if product.stock < 1:
        raise ValueError("Товар закончился")

    # Атомарное обновление: обновится только если баланса хватает (проверка и списание в одном запросе)
    result = session.execute(
        update(User).where(User.id == user_id, User.balance >= amount).values(balance=User.balance - amount)
    )
    if result.rowcount == 0:
        session.rollback()
        raise ValueError("Недостаточно средств (конкурентное изменение)")

    # Атомарное обновление остатка
    result = session.execute(
        update(Product).where(Product.id == product_id, Product.stock >= 1).values(stock=Product.stock - 1)
    )
    if result.rowcount == 0:
        session.rollback()
        raise ValueError("Товар закончился (конкурентное изменение)")

    order = Order(user_id=user_id, product_id=product_id, amount=amount, status="pending")
    session.add(order)
    session.commit()
    return order