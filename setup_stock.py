from decimal import Decimal
from database import engine, Base, SessionLocal
from models import User, Product, Order

def setup_stock():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    session = SessionLocal()
    
    user1 = User(name="alice", balance=Decimal("100.00"))
    user2 = User(name="bob", balance=Decimal("100.00"))
    product = Product(name="Coffee", stock=1)
    session.add(user1)
    session.add(user2)
    session.add(product)
    session.commit()
    print("Setup complete: Alice, Bob (balance=100), Product (stock=1)")
    session.close()

if __name__ == "__main__":
    setup_stock()