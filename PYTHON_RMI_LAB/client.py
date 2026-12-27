import Pyro5.api
import Pyro5.errors
from product import PRODUCT_KEYS


def main():
    print("Connecting to remote Product server...\n")

    try:
        # Loop through our shared product keys (laptop, mobile, tablet)
        for item_type, registry_name in PRODUCT_KEYS.items():
            # Look up the object using PYRONAME: (equivalent to Naming.lookup in Java)
            product = Pyro5.api.Proxy(f"PYRONAME:{registry_name}")

            # Call the methods as if 'product' were a normal local variable!
            print(f"--- {item_type.upper()} ---")
            print(f"Name        : {product.get_name()}")
            print(f"Description : {product.get_description()}")
            print(f"Price       : ${product.get_price():,.2f}\n")

    except Pyro5.errors.NamingError:
        print("Error: Could not find the products. Make sure the Name Server and server.py are running!")
    except Pyro5.errors.CommunicationError:
        print("Error: Could not connect to the server. Is server.py still running?")


if __name__ == "__main__":
    main()