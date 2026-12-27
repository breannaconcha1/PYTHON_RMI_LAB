import Pyro5.api
from product import Product, PRODUCT_KEYS


# 1. Equivalent to ProductImpl.java
# @Pyro5.api.expose tells Pyro5: "Allow remote clients to call methods on this class!"
@Pyro5.api.expose
class ProductImpl(Product):
    def __init__(self, name: str, description: str, price: float):
        self.name = name
        self.description = description
        self.price = price

    def get_name(self) -> str:
        return self.name

    def get_description(self) -> str:
        return self.description

    def get_price(self) -> float:
        return self.price


# 2. Equivalent to ServerImpl.java and Server.java
def main():
    # Create the actual products (the data)
    laptop = ProductImpl("Lenovo ThinkPad", "14-inch Business Laptop", 1200.00)
    mobile = ProductImpl("Samsung Galaxy", "6.2-inch Android Smartphone", 800.00)
    tablet = ProductImpl("Apple iPad", "11-inch Retina Tablet", 600.00)

    # Start the Pyro5 Daemon (the background engine that listens for network calls)
    daemon = Pyro5.api.Daemon()

    # Find the Name Server ("the receptionist") so we can register our products
    ns = Pyro5.api.locate_ns()

    # Register each product with the Daemon and give it a nickname in the Name Server
    products = {
        PRODUCT_KEYS["laptop"]: laptop,
        PRODUCT_KEYS["mobile"]: mobile,
        PRODUCT_KEYS["tablet"]: tablet,
    }

    for key_name, product_obj in products.items():
        uri = daemon.register(product_obj)  # Turns the Python object into a network object
        ns.register(key_name, uri)          # Saves its address under the nickname
        print(f"Registered '{key_name}' -> {uri}")

    print("\nServer is ready and waiting for client requests...")
    daemon.requestLoop()  # Keeps the server running forever until you press Ctrl+C


if __name__ == "__main__":
    main()