from abc import ABC, abstractmethod


class Product(ABC):
    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def get_description(self) -> str:
        pass

    @abstractmethod
    def get_price(self) -> float:
        pass


PRODUCT_KEYS = {
    "laptop": "store.product.laptop",
    "mobile": "store.product.mobile",
    "tablet": "store.product.tablet",
}