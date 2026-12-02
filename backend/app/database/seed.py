# to insert data into the database
# Every time you run seed.py, it clears the existing records and inserts the sample data again. This prevents duplicate records.

# Also, cancelled orders have sales records in our sample database. When calculating actual sales revenue, our agent should account for order status and exclude cancelled orders.

import random
from datetime import date, timedelta

from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.database.connection import engine
from app.database.models import Customer, Product, Order, Sale


# Fixed random seed so generated data remains reproducible
rng = random.Random(42)


def seed_database():

    with Session(engine) as session:

        # Clear existing records before inserting new data
        session.execute(delete(Sale))
        session.execute(delete(Order))
        session.execute(delete(Product))
        session.execute(delete(Customer))

        # 1. Create 20 customers
        customers = [
            Customer(
                customer_id=i,
                name=f"Customer {i}",
                email=f"customer{i}@example.com",
                city=rng.choice([
                    "Delhi", "Mumbai", "Bengaluru",
                    "Chennai", "Hyderabad"
                ])
            )
            for i in range(1, 21)
        ]

        # 2. Create 10 products
        product_details = [
            ("Laptop", "Electronics", 65000),
            ("Mobile", "Electronics", 25000),
            ("Headphones", "Electronics", 3000),
            ("Keyboard", "Accessories", 1500),
            ("Mouse", "Accessories", 800),
            ("Monitor", "Electronics", 12000),
            ("Chair", "Furniture", 7500),
            ("Desk", "Furniture", 10000),
            ("Backpack", "Accessories", 2000),
            ("Tablet", "Electronics", 30000)
        ]

        products = [
            Product(
                product_id=i,
                product_name=name,
                category=category,
                price=price
            )
            for i, (name, category, price)
            in enumerate(product_details, start=1)
        ]

        # 3. Create 50 orders
        orders = []

        for i in range(1, 51):

            order_date = date(2025, 1, 1) + timedelta(
                days=rng.randint(0, 364)
            )

            status = rng.choices(
                ["Delivered", "Shipped", "Cancelled"],
                weights=[80, 15, 5]
            )[0]

            orders.append(
                Order(
                    order_id=i,
                    customer_id=rng.randint(1, 20),
                    order_date=order_date.strftime("%Y-%m-%d"),
                    status=status
                )
            )

        # 4. Create 100-150 sales records
        sales = []
        sale_id = 1

        for order in orders:

            # Each order contains 2 or 3 different products
            selected_products = rng.sample(
                products,
                rng.randint(2, 3)
            )

            for product in selected_products:

                sales.append(
                    Sale(
                        sale_id=sale_id,
                        order_id=order.order_id,
                        product_id=product.product_id,
                        quantity=rng.randint(1, 5),
                        unit_price=round(
                            product.price * rng.uniform(0.9, 1.1),
                            2
                        )
                    )
                )

                sale_id += 1

        # Insert all records
        session.add_all(customers)
        session.add_all(products)
        session.add_all(orders)
        session.add_all(sales)

        session.commit()

        print("Database populated successfully!")
        print(f"Customers: {len(customers)}")
        print(f"Products: {len(products)}")
        print(f"Orders: {len(orders)}")
        print(f"Sales: {len(sales)}")


if __name__ == "__main__":
    seed_database()
