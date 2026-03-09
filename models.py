"""
ByteBites Backend Models

Classes for managing customers, food items, menu, and transactions.
"""


class Customer:
    """Represents a customer in the ByteBites system.
    
    Attributes:
        name (str): Customer's name
        purchase_history (list): List of past transactions
    """
    
    def __init__(self, name: str):
        """Initialize a new customer.
        
        Args:
            name: Customer's name
        """
        self.name = name
        self.purchase_history = []
    
    def add_purchase(self, transaction):
        """Record a purchase transaction for this customer.
        
        Args:
            transaction: Transaction object to add to history
        """
        pass
    
    def get_purchase_history(self):
        """Retrieve all past purchases for this customer.
        
        Returns:
            List of Transaction objects
        """
        pass


class FoodItem:
    """Represents a food item available for purchase.
    
    Attributes:
        name (str): Item name (e.g., "Spicy Burger")
        price (float): Price of the item
        category (str): Category (e.g., "Drinks", "Desserts")
        popularity_rating (float): Rating on a scale (0-5)
    """
    
    def __init__(self, name: str, price: float, category: str, popularity_rating: float):
        """Initialize a new food item.
        
        Args:
            name: Item name
            price: Item price
            category: Item category
            popularity_rating: Popularity rating
        """
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating
    
    def get_details(self):
        """Return a formatted string with item details."""
        pass


class Menu:
    """Manages the collection of all food items available.
    
    Attributes:
        items (list): Collection of all FoodItem objects
    """
    
    def __init__(self):
        """Initialize an empty menu."""
        self.items = []
    
    def add_item(self, food_item: FoodItem):
        """Add a food item to the menu.
        
        Args:
            food_item: FoodItem object to add
        """
        pass
    
    def filter_by_category(self, category: str):
        """Filter menu items by category.
        
        Args:
            category: Category to filter by
            
        Returns:
            List of FoodItem objects in the specified category
        """
        return [item for item in self.items if item.category == category]
    
    def get_all_items(self):
        """Retrieve all items in the menu.
        
        Returns:
            List of all FoodItem objects
        """
        return self.items
    
    def sort_by_popularity(self):
        """Sort menu items by popularity rating in descending order.
        
        Returns:
            List of FoodItem objects sorted by popularity (highest first)
        """
        return sorted(self.items, key=lambda item: item.popularity_rating, reverse=True)


class Transaction:
    """Represents a single purchase transaction.
    
    Attributes:
        items (list): List of FoodItem objects in this transaction
        total_cost (float): Computed total cost of the transaction
    """
    
    def __init__(self):
        """Initialize a new transaction."""
        self.items = []
        self.total_cost = 0.0
    
    def add_item(self, food_item: FoodItem):
        """Add a food item to this transaction.
        
        Args:
            food_item: FoodItem object to add
        """
        pass
    
    def calculate_total(self):
        """Calculate and return the total cost of all items.
        
        Returns:
            float: Total cost
        """
        self.total_cost = sum(item.price for item in self.items)
        return self.total_cost
    
    def get_items(self):
        """Retrieve all items in this transaction.
        
        Returns:
            List of FoodItem objects
        """
        pass
