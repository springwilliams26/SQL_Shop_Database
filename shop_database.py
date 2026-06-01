from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker, relationship


# Database Connection
engine = create_engine("sqlite:///shop.db")

Base = declarative_base()

Session = sessionmaker(bind=engine)

# Create a working session using the engine
session = Session()

# Models
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    email = Column(String, unique=True)

    orders = relationship("Order", back_populates="user")


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    price = Column(Integer)

    orders = relationship("Order", back_populates="product")
    

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id")
    )

    quantity = Column(Integer)

    status = Column(Boolean, default=False)

    user = relationship("User", back_populates="orders")

    product = relationship("Product", back_populates="orders")
    
    
Base.metadata.create_all(engine)

print("Tables created successfully!")


# Add users
user1 = User(name="Spring", email="spring@example.com")
user2 = User(name="Bob", email="bob@example.com")

session.add(user1)
session.add(user2)

session.commit()

print("Users added successfully!")


# Add products
product1 = Product(name="Laptop", price=1000)
product2 = Product(name="Mouse", price=25)
product3 = Product(name="Keyboard", price=75)

session.add(product1)
session.add(product2)
session.add(product3)

session.commit()

print("Products added successfully!")


# Add orders
order1 = Order(user_id=1, product_id=1, quantity=1, status=True)
order2 = Order(user_id=1, product_id=2, quantity=2, status=False)
order3 = Order(user_id=2, product_id=2, quantity=1, status=True)
order4 = Order(user_id=2, product_id=3, quantity=3, status=False)

session.add(order1)
session.add(order2)
session.add(order3)
session.add(order4)

session.commit()

print("Orders added successfully!")


# Retrieve all users
users = session.query(User).all()

print("\nAll Users:")

for user in users:
    print(user.id, user.name, user.email)
    
    
# Retrieve all products
products = session.query(Product).all()

print("\nAll Products:")

for product in products:
    print(product.id, product.name, product.price)
    

# Retrieve all orders
orders = session.query(Order).all()

print("\nAll Orders:")

for order in orders:
    print(
        order.user.name,
        "ordered",
        order.quantity,
        order.product.name
    )
    
# Update a product's price
product_to_update = session.query(Product).filter_by(name="Mouse").first()

product_to_update.price = 30

session.commit()

print("\nMouse price updated successfully!")

print("Updated Product:")
print(product_to_update.name, product_to_update.price)


# Query all orders that are not shipped
not_shipped_orders = session.query(Order).filter_by(status=False).all()

print("\nOrders Not Shipped:")

for order in not_shipped_orders:
    print(
        order.user.name,
        "ordered",
        order.quantity,
        order.product.name
    )


# Count total orders per user
users = session.query(User).all()

print("\nTotal Orders Per User:")

for user in users:
    print(user.name, "-", len(user.orders), "orders")


# Delete a user by ID
user_to_delete = session.query(User).filter_by(id=2).first()

session.delete(user_to_delete)

session.commit()

print("\nUser deleted successfully!")

