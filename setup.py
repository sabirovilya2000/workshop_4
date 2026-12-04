from decimal import Decimal
from database import engine, Base, SessionLocal
from models import User, Product, Order

def setup_data():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    session = SessionLocal()
    
    user = User(name="alice", balance=Decimal("100.00"))
    product = Product(name="Coffee", stock=10)
    session.add(user)
    session.add(product)
    session.commit()
    print("Setup complete: User Alice (balance=100), Product (stock=10)")
    session.close()

if __name__ == "__main__":
    setup_data()