"""
Pytest tests for ByteBites models.
Tests cover transaction calculations, menu filtering, and popularity sorting.
"""

import pytest
from models import Customer, FoodItem, Menu, Transaction


class TestTransactionCalculateTotal:
    """Test suite for Transaction.calculate_total() method."""
    
    def test_calculate_total_single_item(self):
        """Test total calculation with a single item."""
        transaction = Transaction()
        item = FoodItem("Burger", 9.99, "Main", 4.5)
        transaction.add_item(item)
        
        total = transaction.calculate_total()
        assert total == 9.99
        assert transaction.total_cost == 9.99
    
    def test_calculate_total_multiple_items(self):
        """Test total calculation with multiple items."""
        transaction = Transaction()
        burger = FoodItem("Burger", 9.99, "Main", 4.5)
        fries = FoodItem("Fries", 3.50, "Sides", 4.2)
        soda = FoodItem("Soda", 2.99, "Drinks", 3.8)
        
        transaction.add_item(burger)
        transaction.add_item(fries)
        transaction.add_item(soda)
        
        total = transaction.calculate_total()
        assert total == pytest.approx(16.48)
        assert transaction.total_cost == pytest.approx(16.48)
    
    def test_calculate_total_empty_transaction(self):
        """Test total calculation with no items."""
        transaction = Transaction()
        total = transaction.calculate_total()
        
        assert total == 0.0
        assert transaction.total_cost == 0.0
    
    def test_calculate_total_expensive_items(self):
        """Test total calculation with expensive items."""
        transaction = Transaction()
        steak = FoodItem("Premium Steak", 24.99, "Main", 4.8)
        wine = FoodItem("Wine", 15.00, "Drinks", 4.6)
        
        transaction.add_item(steak)
        transaction.add_item(wine)
        
        total = transaction.calculate_total()
        assert total == pytest.approx(39.99)


class TestMenuFilterByCategory:
    """Test suite for Menu.filter_by_category() method."""
    
    def test_filter_by_category_drinks(self):
        """Test filtering menu items by 'Drinks' category."""
        menu = Menu()
        soda = FoodItem("Soda", 2.99, "Drinks", 3.8)
        juice = FoodItem("Orange Juice", 3.50, "Drinks", 4.1)
        burger = FoodItem("Burger", 9.99, "Main", 4.5)
        
        menu.add_item(soda)
        menu.add_item(juice)
        menu.add_item(burger)
        
        drinks = menu.filter_by_category("Drinks")
        assert len(drinks) == 2
        assert soda in drinks
        assert juice in drinks
        assert burger not in drinks
    
    def test_filter_by_category_desserts(self):
        """Test filtering menu items by 'Desserts' category."""
        menu = Menu()
        cake = FoodItem("Chocolate Cake", 5.99, "Desserts", 4.7)
        ice_cream = FoodItem("Ice Cream", 3.99, "Desserts", 4.6)
        burger = FoodItem("Burger", 9.99, "Main", 4.5)
        
        menu.add_item(cake)
        menu.add_item(ice_cream)
        menu.add_item(burger)
        
        desserts = menu.filter_by_category("Desserts")
        assert len(desserts) == 2
        assert cake in desserts
        assert ice_cream in desserts
    
    def test_filter_by_category_no_matches(self):
        """Test filtering with a category that has no items."""
        menu = Menu()
        burger = FoodItem("Burger", 9.99, "Main", 4.5)
        fries = FoodItem("Fries", 3.50, "Sides", 4.2)
        
        menu.add_item(burger)
        menu.add_item(fries)
        
        soups = menu.filter_by_category("Soups")
        assert len(soups) == 0
        assert soups == []
    
    def test_filter_by_category_empty_menu(self):
        """Test filtering an empty menu."""
        menu = Menu()
        
        drinks = menu.filter_by_category("Drinks")
        assert len(drinks) == 0


class TestMenuSortByPopularity:
    """Test suite for Menu.sort_by_popularity() method."""
    
    def test_sort_by_popularity_basic(self):
        """Test sorting items by popularity rating in descending order."""
        menu = Menu()
        item1 = FoodItem("Item 1", 5.00, "Main", 3.0)
        item2 = FoodItem("Item 2", 5.00, "Main", 4.5)
        item3 = FoodItem("Item 3", 5.00, "Main", 2.0)
        
        menu.add_item(item1)
        menu.add_item(item2)
        menu.add_item(item3)
        
        sorted_items = menu.sort_by_popularity()
        assert sorted_items[0] == item2  # 4.5
        assert sorted_items[1] == item1  # 3.0
        assert sorted_items[2] == item3  # 2.0
    
    def test_sort_by_popularity_high_variance(self):
        """Test sorting with items that have very different popularity ratings."""
        menu = Menu()
        burger = FoodItem("Burger", 9.99, "Main", 4.8)
        salad = FoodItem("Salad", 8.50, "Main", 2.1)
        pizza = FoodItem("Pizza", 12.00, "Main", 4.9)
        soup = FoodItem("Soup", 4.99, "Main", 3.5)
        
        menu.add_item(burger)
        menu.add_item(salad)
        menu.add_item(pizza)
        menu.add_item(soup)
        
        sorted_items = menu.sort_by_popularity()
        ratings = [item.popularity_rating for item in sorted_items]
        
        # Should be in descending order: 4.9, 4.8, 3.5, 2.1
        assert ratings == [4.9, 4.8, 3.5, 2.1]
    
    def test_sort_by_popularity_single_item(self):
        """Test sorting with only one item."""
        menu = Menu()
        item = FoodItem("Only Item", 5.00, "Main", 4.0)
        menu.add_item(item)
        
        sorted_items = menu.sort_by_popularity()
        assert len(sorted_items) == 1
        assert sorted_items[0] == item
    
    def test_sort_by_popularity_empty_menu(self):
        """Test sorting an empty menu."""
        menu = Menu()
        
        sorted_items = menu.sort_by_popularity()
        assert len(sorted_items) == 0
    
    def test_sort_by_popularity_equal_ratings(self):
        """Test sorting with items that have equal popularity ratings."""
        menu = Menu()
        item1 = FoodItem("Item 1", 5.00, "Main", 4.0)
        item2 = FoodItem("Item 2", 6.00, "Main", 4.0)
        item3 = FoodItem("Item 3", 4.00, "Main", 4.0)
        
        menu.add_item(item1)
        menu.add_item(item2)
        menu.add_item(item3)
        
        sorted_items = menu.sort_by_popularity()
        assert len(sorted_items) == 3
        # All should have 4.0 rating
        for item in sorted_items:
            assert item.popularity_rating == 4.0
