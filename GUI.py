from client_class import Client
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QLineEdit, QPushButton, QStackedWidget, QMessageBox, QComboBox,    
                             QTextEdit, QFileDialog, QTabWidget,QTableWidgetItem, QTableWidget,QInputDialog, QGridLayout)
from PyQt5.QtGui import QFont, QPixmap
from PyQt5.QtCore import Qt
import sys
import os
import json

class HomePage(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AUB Boutique")
        self.resize(400, 300)

        layout_homepage_V = QVBoxLayout()

        self.client = Client(1934,0)
        self.client.start_connection()

        self.register_button = QPushButton("Register")
        self.login_button = QPushButton("Login")

        self.register_button.setFixedHeight(50)
        self.login_button.setFixedHeight(50)

        layout_homepage_V.addWidget(self.register_button)
        layout_homepage_V.addWidget(self.login_button)

        self.setLayout(layout_homepage_V)

        self.register_button.clicked.connect(self.open_registration)
        self.login_button.clicked.connect(self.open_login)

    def open_registration(self):
        """Navigate to the RegistrationPage."""
        self.registration_page = RegistrationPage(self.client)
        self.registration_page.show()
        self.close()

    def open_login(self):
        """Navigate to the LoginPage."""
        self.login_page = LoginPage(self.client)
        self.login_page.show()
        self.close()
class RegistrationPage(QWidget):
    def __init__(self, client):
        super().__init__()
        self.setWindowTitle("Registration")
        self.resize(400, 500)

        layout_registration_V = QVBoxLayout()

        self.client = client

        self.name_label = QLabel("Name:")
        self.username_label = QLabel("Username:")
        self.email_label = QLabel("Email:")
        self.password_label = QLabel("Password:")
        self.confirm_password_label = QLabel("Confirm Password:")

        self.name_input = QLineEdit()
        self.username_input = QLineEdit()
        self.email_input = QLineEdit()
        self.password_input = QLineEdit()
        self.confirm_password_input = QLineEdit()

        self.password_input.setEchoMode(QLineEdit.Password)
        self.confirm_password_input.setEchoMode(QLineEdit.Password)

        self.register_button = QPushButton("Register")
        self.return_home_button = QPushButton("Back to Home")

        layout_registration_V.addWidget(self.name_label)
        layout_registration_V.addWidget(self.name_input)
        layout_registration_V.addWidget(self.username_label)
        layout_registration_V.addWidget(self.username_input)
        layout_registration_V.addWidget(self.email_label)
        layout_registration_V.addWidget(self.email_input)
        layout_registration_V.addWidget(self.password_label)
        layout_registration_V.addWidget(self.password_input)
        layout_registration_V.addWidget(self.confirm_password_label)
        layout_registration_V.addWidget(self.confirm_password_input)
        layout_registration_V.addWidget(self.register_button)
        layout_registration_V.addWidget(self.return_home_button)

        self.setLayout(layout_registration_V)

        self.register_button.clicked.connect(self.register)
        self.return_home_button.clicked.connect(self.return_to_home)

    def register(self):
        name = self.name_input.text()
        username = self.username_input.text()
        email = self.email_input.text()
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()

        if not all([name, username, email, password, confirm_password]):
            QMessageBox.warning(self, "Error", "Please fill in all fields")
            return

        if password != confirm_password:
            QMessageBox.warning(self, "Error", "Passwords do not match")
            return

        try:
            result = self.client.register(username, email, password, name)

            if "successful" in result:
                QMessageBox.information(self, "Success", "Registration Successful")
                self.return_to_home()
            else:
                QMessageBox.warning(self, "Error", "Registration Failed")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"An error occurred: {str(e)}")

    def return_to_home(self):
        """Go back to the HomePage."""
        self.home_page = HomePage()
        self.home_page.show()
        self.close()

class LoginPage(QWidget):
    def __init__(self, client):
        super().__init__()
        self.setWindowTitle("Login")
        self.resize(400, 300)

        layout_login_V = QVBoxLayout()

        self.client = client   

        self.username_label = QLabel("Username:")
        self.password_label = QLabel("Password:")

        self.username_input = QLineEdit()
        self.password_input = QLineEdit()

        self.password_input.setEchoMode(QLineEdit.Password)

        self.login_button = QPushButton("Login")
        self.return_home_button = QPushButton("Back to Home")

        layout_login_V.addWidget(self.username_label)
        layout_login_V.addWidget(self.username_input)
        layout_login_V.addWidget(self.password_label)
        layout_login_V.addWidget(self.password_input)
        layout_login_V.addWidget(self.login_button)
        layout_login_V.addWidget(self.return_home_button)

        self.setLayout(layout_login_V)

        self.login_button.clicked.connect(self.login)
        self.return_home_button.clicked.connect(self.return_to_home)

    def login(self):
        username = self.username_input.text()
        password = self.password_input.text()

        if not all([username, password]):
            QMessageBox.warning(self, "Error", "Please fill in all fields")
            return

        try:
            result = self.client.login(username, password)

            if "successful" in result:
                QMessageBox.information(self, "Success", "Login Successful")
                self.MainPage()
            else:
                QMessageBox.warning(self, "Error", "Login Failed")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"An error occurred: {str(e)}")

    def return_to_home(self):
        """Go back to the HomePage."""
        self.home_page = HomePage()
        self.home_page.show()
        self.close()

    def MainPage(self):
        """Navigate to MainPage."""
        self.Main_Page = MainPage(self.client)
        self.Main_Page.show()
        self.close()


class MainPage(QWidget):
    def __init__(self, client):
        super().__init__()
        self.setWindowTitle("MainPage")
        self.resize(400, 300)

        self.client = client

        layout_homePage_V = QVBoxLayout()

        self.view_product_button = QPushButton("View Products")
        self.search_button = QPushButton("Search Products")
        self.message_button = QPushButton("Send Message")
        self.filter_by_owner_button = QPushButton("Filter by Owner")
        self.post_item_button = QPushButton("Post Item for Sale")
        self.filter_by_budget_button = QPushButton("Filter by Budget")
        self.logout_button = QPushButton("Logout")

        # Set button heights
        buttons = [self.view_product_button, self.search_button, self.message_button,
                   self.filter_by_owner_button, self.post_item_button, self.filter_by_budget_button, self.logout_button]
        for button in buttons:
            button.setFixedHeight(50)

        # Add buttons to layout
        layout_homePage_V.addWidget(self.view_product_button)
        layout_homePage_V.addWidget(self.filter_by_owner_button)
        layout_homePage_V.addWidget(self.filter_by_budget_button)
        layout_homePage_V.addWidget(self.search_button)
        layout_homePage_V.addWidget(self.message_button)
        layout_homePage_V.addWidget(self.post_item_button)
        layout_homePage_V.addWidget(self.logout_button)

        self.setLayout(layout_homePage_V)

        # Button actions
        self.view_product_button.clicked.connect(self.view_product)
        self.search_button.clicked.connect(self.search)
        self.message_button.clicked.connect(self.message)
        self.filter_by_owner_button.clicked.connect(self.filter_by_owner)
        self.post_item_button.clicked.connect(self.post_item)
        self.filter_by_budget_button.clicked.connect(self.filter_by_budget)
        self.logout_button.clicked.connect(self.logout)

    def view_product(self):
        self.view_products_page = View_Products(self.client)
        self.view_products_page.show()
        self.close()

    def search(self):
        self.search_page = Search(self.client)
        self.search_page.show()
        self.close()

    def message(self):
        self.message_page = message(self.client)
        self.message_page.show()
        self.close()

    def filter_by_owner(self):
        self.filter_by_owner_page = Filter_by_Owner(self.client)
        self.filter_by_owner_page.show()
        self.close()

    def post_item(self):
        self.post_item_page = PostItemPage(self.client)
        self.post_item_page.show()
        self.close()

    def filter_by_budget(self):
        self.filter_by_budget_page = FilterByBudgetPage(self.client)
        self.filter_by_budget_page.show()
        self.close()

    def logout(self):
        self.homepage = HomePage()
        self.homepage.show()
        self.close()

class FilterByBudgetPage(QWidget):
    def __init__(self, client):
        super().__init__()
        self.setWindowTitle("Filter by Budget")
        self.client = client
        self.cart = []  # Shared cart list
        self.resize(1000, 600)

        layout = QVBoxLayout()

        # Budget input
        self.budget_label = QLabel("Enter your budget ($):")
        self.budget_input = QLineEdit()
        self.budget_input.setPlaceholderText("Enter budget")
        self.filter_button = QPushButton("Filter by Budget")
        self.filter_button.clicked.connect(self.filter_by_budget)
        
        # Table for filtered results
        self.result_table = QTableWidget()
        self.result_table.setColumnCount(7)
        self.result_table.setHorizontalHeaderLabels(
            ["ID", "Name", "Price", "Description", "Owner", "Add to Cart", "Image"]
        )
        self.result_table.horizontalHeader().setStretchLastSection(True)
        self.result_table.verticalHeader().setVisible(False)

        # Back and Checkout buttons
        self.button_layout = QHBoxLayout()
        self.back_to_main_button = QPushButton("Back to Main")
        self.back_to_main_button.clicked.connect(self.back_to_main)
        self.checkout_button = QPushButton("Checkout")
        self.checkout_button.clicked.connect(self.checkout)

        layout.addWidget(self.budget_label)
        layout.addWidget(self.budget_input)
        layout.addWidget(self.filter_button)
        layout.addWidget(self.result_table)
        self.button_layout.addWidget(self.back_to_main_button)
        self.button_layout.addWidget(self.checkout_button)
        layout.addLayout(self.button_layout)

        self.setLayout(layout)

    def back_to_main(self):
        """Navigate back to the main page."""
        self.main_page = MainPage(self.client)
        self.main_page.show()
        self.close()

    def filter_by_budget(self):
        """Filter products based on budget."""
        try:
            budget = self.budget_input.text().strip()
            if not budget.isdigit():
                QMessageBox.warning(self, "Error", "Budget must be a numeric value.")
                return

            budget = float(budget)
            self.client.set_budget(budget)  # Set the budget in the client
            result = self.client.filter_by_budget()

            if not result or isinstance(result, str):
                QMessageBox.warning(self, "Error", "No items found or server returned an error.")
                return

            self.display_results(result)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Filtering failed: {str(e)}")

    def display_results(self, items_json):
        """Display the filtered items in the table."""
        try:
            items = json.loads(items_json)
            self.result_table.setRowCount(len(items))

            for row, item in enumerate(items):
                self.result_table.setItem(row, 0, QTableWidgetItem(str(item.get("id", "N/A"))))
                self.result_table.setItem(row, 1, QTableWidgetItem(item.get("name", "N/A")))
                self.result_table.setItem(row, 2, QTableWidgetItem(f"${item.get('price', 0)}"))
                self.result_table.setItem(row, 3, QTableWidgetItem(item.get("description", "No description")))
                self.result_table.setItem(row, 4, QTableWidgetItem(item.get("owner", "N/A")))

                # Add "Add to Cart" button
                add_to_cart_button = QPushButton("Add to Cart")
                add_to_cart_button.clicked.connect(lambda _, p=item: self.add_to_cart(p))
                self.result_table.setCellWidget(row, 5, add_to_cart_button)

                # Handle optional images
                image_path = item.get("image_path", None)
                if image_path and os.path.exists(image_path):
                    pixmap = QPixmap(image_path)
                    pixmap = pixmap.scaled(100, 100, Qt.KeepAspectRatio)
                    image_label = QLabel()
                    image_label.setPixmap(pixmap)
                    self.result_table.setCellWidget(row, 6, image_label)
                else:
                    self.result_table.setItem(row, 6, QTableWidgetItem("No Image"))

        except Exception as e:
            print(f"Error displaying results: {e}")
            QMessageBox.critical(self, "Error", "An error occurred while displaying results.")

    def add_to_cart(self, item):
        """Add an item to the cart and refresh the filtered list."""
        self.cart.append(item)
        QMessageBox.information(self, "Cart", f"Added {item['name']} to the cart.")
        self.filter_by_budget()  # Refresh filtered list

    def checkout(self):
        """Navigate to the checkout page if the cart is not empty."""
        if not self.cart:
            QMessageBox.warning(self, "Cart is Empty", "Your cart is empty. Please add items to the cart before checking out.")
            return
        self.checkout_page = CheckoutPage(self.client, self.cart)
        self.checkout_page.show()
        self.close()

class View_Products(QWidget):
    def __init__(self, client):
        super().__init__()
        self.setWindowTitle("View Products")
        self.client = client
        self.resize(800, 600)
        self.cart = []  # Initialize the cart
        self.products_data = []  # To store fetched products data

        # Main layout
        self.main_layout = QVBoxLayout()

        # Table to display products
        self.product_table = QTableWidget()
        self.product_table.setColumnCount(8)
        self.product_table.setHorizontalHeaderLabels(
            ["ID", "Name", "Price", "Description", "Owner", "Available Quantity", "Average Rating", "Add to Cart"]
        )
        self.product_table.horizontalHeader().setStretchLastSection(True)
        self.product_table.verticalHeader().setDefaultSectionSize(100)
        self.main_layout.addWidget(self.product_table)

        # Loading label
        self.loading_label = QLabel("Loading...")
        self.loading_label.setAlignment(Qt.AlignCenter)
        self.loading_label.setVisible(False)
        self.main_layout.addWidget(self.loading_label)

        # Back and Checkout buttons
        self.button_layout = QHBoxLayout()
        self.back_button = QPushButton("Back to Main")
        self.back_button.clicked.connect(self.back_to_main)
        self.checkout_button = QPushButton("Checkout")
        self.checkout_button.clicked.connect(self.checkout)
        self.button_layout.addWidget(self.back_button)
        self.button_layout.addWidget(self.checkout_button)

        self.main_layout.addLayout(self.button_layout)
        self.setLayout(self.main_layout)

        # Load products from the server
        self.load_products()

    def load_products(self):
        """Load products from the server and display them in the table."""
        self.loading_label.setVisible(True)  # Show the loading label
        self.product_table.setRowCount(0)  # Clear the table
        try:
            # Fetch raw data from the server
            raw_data = self.client.get_items()
            print(f"Raw server response: {raw_data}")  # Log the raw response for debugging

            # Check for empty or invalid responses
            if not raw_data.strip():
                raise ValueError("Received empty response from server.")

            if raw_data.startswith('{') or raw_data.startswith('['): 
                self.products_data = json.loads(raw_data)
            else:
                raise ValueError("The server did not return valid JSON.")

            # Validate the data structure
            if not isinstance(self.products_data, list):
                raise ValueError("Expected a list of products, but got a different structure.")

            # Check if there are any products to display
            if not self.products_data:
                QMessageBox.warning(self, "No Products", "No products received from the server.")
                return

            # Display the products in the table
            self.display_products()

        except json.JSONDecodeError as e:
            print(f"JSONDecodeError: {e}")  # Log the JSON parsing error
            QMessageBox.critical(self, "Error", "Failed to parse server response as JSON.")
        except ValueError as e:
            print(f"ValueError: {e}")  # Log validation errors
            QMessageBox.warning(self, "Error", str(e))
        except Exception as e:
            print(f"Unexpected Error: {e}")  # Log unexpected errors
            QMessageBox.critical(self, "Error", f"Failed to load products: {str(e)}")
        finally:
            self.loading_label.setVisible(False)  # Hide the loading label

    def display_products(self):
        """Display all products in the table with error handling and validation."""
        self.product_table.setRowCount(len(self.products_data))  # Set the table row count

        for row, product in enumerate(self.products_data):
            if not isinstance(product, dict):
                QMessageBox.warning(self, "Error", f"Product at row {row} is not a valid dictionary.")
                continue

            try:
                # Extract product details
                product_id = str(product.get("id", "N/A"))
                name = product.get("name", "N/A")
                price = f"${product.get('price', 0):.2f}"
                description = product.get("description", "No description")
                owner = product.get("owner", "N/A")
                available_quantity = product.get("available_quantity", 0)
                average_rating = f"{product.get('average_rating', 0):.1f}/5 stars"

                # Populate table cells with product details
                self.product_table.setItem(row, 0, QTableWidgetItem(product_id))
                self.product_table.setItem(row, 1, QTableWidgetItem(name))
                self.product_table.setItem(row, 2, QTableWidgetItem(price))
                self.product_table.setItem(row, 3, QTableWidgetItem(description))
                self.product_table.setItem(row, 4, QTableWidgetItem(owner))
                self.product_table.setItem(row, 5, QTableWidgetItem(str(available_quantity)))
                self.product_table.setItem(row, 6, QTableWidgetItem(average_rating))

                # Add "Add to Cart" button
                add_to_cart_button = QPushButton("Add to Cart")
                add_to_cart_button.setEnabled(available_quantity > 0)  # Disable if quantity is 0
                add_to_cart_button.clicked.connect(lambda _, p=product: self.add_to_cart(p))
                self.product_table.setCellWidget(row, 7, add_to_cart_button)

                # Handle product image
                image_path = product.get("image", None)
                if image_path and os.path.exists(image_path):
                    pixmap = QPixmap(image_path)
                    pixmap = pixmap.scaled(100, 100, Qt.KeepAspectRatio)
                    image_label = QLabel()
                    image_label.setPixmap(pixmap)
                    self.product_table.setCellWidget(row, 4, image_label)
                else:
                    self.product_table.setItem(row, 4, QTableWidgetItem("No Image"))
            except Exception as e:
                print(f"Error displaying product at row {row}: {e}")
                for col in range(8):
                    self.product_table.setItem(row, col, QTableWidgetItem("Error"))
    def add_to_cart(self, product):
        """Add a product to the cart and refresh the product list."""
        self.cart.append(product)
        QMessageBox.information(self, "Cart", f"Added {product['name']} to the cart.")
        self.load_products()  # Refresh product list

    def checkout(self):
        """Navigate to the checkout page if the cart is not empty."""
        if not self.cart:
            QMessageBox.warning(self, "Cart is Empty", "Your cart is empty. Please add items to the cart before checking out.")
            return
        self.checkout_page = CheckoutPage(self.client, self.cart)
        self.checkout_page.show()
        self.close()

    def back_to_main(self):
        """Navigate back to the main page."""
        self.main_page = MainPage(self.client)  # Replace with actual main page implementation
        self.main_page.show()
        self.close()

class Search(QWidget):
    def __init__(self, client):
        super().__init__()
        self.setWindowTitle("Search Products")
        self.client = client
        self.cart = []  # To store items added to the cart
        self.resize(1000, 600)

        self.main_layout = QVBoxLayout()

        # Search input
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Enter product name or description...")
        self.search_button = QPushButton("Search")
        self.search_button.clicked.connect(self.search)

        # Result table
        self.result_table = QTableWidget()
        self.result_table.setColumnCount(8)
        self.result_table.setHorizontalHeaderLabels(
            ["ID", "Name", "Price", "Description", "Owner", "Available Quantity", "Average Rating", "Add to Cart"]
        )
        self.result_table.horizontalHeader().setStretchLastSection(True)
        self.result_table.verticalHeader().setVisible(False)

        # Back and Checkout buttons
        self.button_layout = QHBoxLayout()
        self.back_to_main_button = QPushButton("Back to Main")
        self.back_to_main_button.clicked.connect(self.back_to_main)
        self.checkout_button = QPushButton("Checkout")
        self.checkout_button.clicked.connect(self.checkout)
        self.button_layout.addWidget(self.back_to_main_button)
        self.button_layout.addWidget(self.checkout_button)

        self.main_layout.addWidget(self.search_input)
        self.main_layout.addWidget(self.search_button)
        self.main_layout.addWidget(self.result_table)
        self.main_layout.addLayout(self.button_layout)

        self.setLayout(self.main_layout)

    def back_to_main(self):
        """Navigate back to the main page."""
        self.main_page = MainPage(self.client)
        self.main_page.show()
        self.close()

    def search(self):
        """Search for products by name or description."""
        search_query = self.search_input.text().strip()
        if not search_query:
            QMessageBox.warning(self, "Error", "Please enter a search term.")
            return

        self.loading_label.setVisible(True)
        self.result_table.setRowCount(0)
        try:
            search_results = self.client.search_product(search_query)

            if search_results.startswith('{') or search_results.startswith('['):
                products = json.loads(search_results)
            else:
                QMessageBox.critical(self, "Error", "The server did not return valid JSON.")
                return

            if not isinstance(products, list):
                raise ValueError("Expected a list of products, but got something else.")

            if not products:
                QMessageBox.warning(self, "No Results", "No products found matching your search.")
                return

            self.display_search_results(products)
        except json.JSONDecodeError:
            QMessageBox.critical(self, "Error", "Failed to parse server response as JSON.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Search failed: {str(e)}")
        finally:
            self.loading_label.setVisible(False)

    def display_search_results(self, products):
        """Display search results in the table, including images."""
        self.result_table.setRowCount(len(products))

        for row, product in enumerate(products):
            try:
                self.result_table.setItem(row, 0, QTableWidgetItem(str(product.get("id", "N/A"))))
                self.result_table.setItem(row, 1, QTableWidgetItem(product.get("name", "N/A")))
                self.result_table.setItem(row, 2, QTableWidgetItem(f"${product.get('price', 0)}"))
                self.result_table.setItem(row, 3, QTableWidgetItem(product.get("description", "No description")))
                self.result_table.setItem(row, 4, QTableWidgetItem(product.get("owner", "N/A")))
                available_quantity = product.get("available_quantity", 0)
                self.result_table.setItem(row, 5, QTableWidgetItem(str(available_quantity)))
                average_rating = product.get("average_rating", 0)
                self.result_table.setItem(row, 6, QTableWidgetItem(f"{average_rating}/5 stars"))

                # Add "Add to Cart" button
                add_to_cart_button = QPushButton("Add to Cart")
                add_to_cart_button.setEnabled(available_quantity > 0)  # Disable if quantity is 0
                add_to_cart_button.clicked.connect(lambda _, p=product: self.add_to_cart(p))
                self.result_table.setCellWidget(row, 7, add_to_cart_button)

                # Add a rate button for each product
                rate_button = QPushButton("Rate")
                rate_button.clicked.connect(lambda _, p=product: self.rate_product(p))
                self.result_table.setCellWidget(row, 6, rate_button)
                
                image_path = product.get("image_path", None)
                if image_path and os.path.exists(image_path):
                    pixmap = QPixmap(image_path)
                    pixmap = pixmap.scaled(100, 100, Qt.KeepAspectRatio)
                    image_label = QLabel()
                    image_label.setPixmap(pixmap)
                    self.result_table.setCellWidget(row, 4, image_label)
                else:
                    self.result_table.setItem(row, 4, QTableWidgetItem("No Image"))
            except Exception as e:
                for col in range(8):
                    self.result_table.setItem(row, col, QTableWidgetItem("Error"))
                print(f"Error displaying product: {e}")

    def rate_product(self, product):
        """Rate a product and refresh search results."""
        rating, ok = QInputDialog.getInt(self, "Rate Product", "Enter your rating (1-5):", min=1, max=5)
        if ok:
            try:
                result = self.client.rate_product(product["id"], rating)
                if result:
                    QMessageBox.information(self, "Success", "Rating submitted successfully!")
                    self.search()  # Refresh results to update the average rating
                else:
                    QMessageBox.warning(self, "Error", "Failed to submit rating.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"An error occurred: {str(e)}")


    def add_to_cart(self, product):
        """Add a product to the cart and refresh search results."""
        self.cart.append(product)
        QMessageBox.information(self, "Cart", f"Added {product['name']} to the cart.")
        self.search()  # Refresh search results

    def checkout(self):
        """Navigate to the checkout page if the cart is not empty."""
        if not self.cart:
            QMessageBox.warning(self, "Cart is Empty", "Your cart is empty. Please add items to the cart before checking out.")
            return
        self.checkout_page = CheckoutPage(self.client, self.cart)
        self.checkout_page.show()
        self.close()

class message(QWidget):
    def __init__(self, client):
        super().__init__()
        self.setWindowTitle("Messaging")
        self.resize(400, 300)
        self.client = client

        layout = QVBoxLayout()

        # Recipient username input
        self.username_label = QLabel("Recipient Username:")
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter recipient's username")

        # Message input
        self.message_label = QLabel("Message:")
        self.message_input = QTextEdit()
        self.message_input.setPlaceholderText("Enter your message")

        # Send message button
        self.send_button = QPushButton("Send Message")
        self.send_button.clicked.connect(self.send_message)

        # Back to main button
        self.back_button = QPushButton("Back to Main")
        self.back_button.clicked.connect(self.back_to_main)

        layout.addWidget(self.username_label)
        layout.addWidget(self.username_input)
        layout.addWidget(self.message_label)
        layout.addWidget(self.message_input)
        layout.addWidget(self.send_button)
        layout.addWidget(self.back_button)

        self.setLayout(layout)

    def send_message(self):
        """Send a P2P message."""
        recipient_username = self.username_input.text().strip()
        message = self.message_input.toPlainText().strip()

        if not recipient_username or not message:
            QMessageBox.warning(self, "Error", "Both recipient username and message are required.")
            return

        try:
            self.client.send_message_p2p(recipient_username)
            QMessageBox.information(self, "Success", "Message sent successfully.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to send message: {str(e)}")

    def back_to_main(self):
        """Navigate back to the main page."""
        self.main_page = MainPage(self.client)
        self.main_page.show()
        self.close()
            
class Filter_by_Owner(QWidget):
    def __init__(self, client):
        super().__init__()
        self.setWindowTitle("Filter by Owner")
        self.client = client
        self.cart = []  # To store items added to the cart
        self.resize(1000, 600)

        self.main_layout = QVBoxLayout()

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter owner's username")

        self.filter_button = QPushButton("Filter by Owner")
        self.filter_button.clicked.connect(self.filter_by_owner)

        self.filter_result_table = QTableWidget()
        self.filter_result_table.setColumnCount(8)
        self.filter_result_table.setHorizontalHeaderLabels(
            ["ID", "Name", "Price", "Description", "Owner", "Available Quantity", "Average Rating", "Add to Cart"]
        )
        self.filter_result_table.horizontalHeader().setStretchLastSection(True)
        self.filter_result_table.verticalHeader().setVisible(False)

        # Back and Checkout buttons
        self.button_layout = QHBoxLayout()
        self.back_to_main_button = QPushButton("Back to Main")
        self.back_to_main_button.clicked.connect(self.back_to_main)
        self.checkout_button = QPushButton("Checkout")
        self.checkout_button.clicked.connect(self.checkout)
        self.button_layout.addWidget(self.back_to_main_button)
        self.button_layout.addWidget(self.checkout_button)

        self.main_layout.addWidget(self.username_input)
        self.main_layout.addWidget(self.filter_button)
        self.main_layout.addWidget(self.filter_result_table)
        self.main_layout.addLayout(self.button_layout)

        self.setLayout(self.main_layout)

    def back_to_main(self):
        """Navigate back to the main page."""
        self.main_page = MainPage(self.client)
        self.main_page.show()
        self.close()

    def filter_by_owner(self):
        """Filter products based on owner's username and show their images."""
        owner_username = self.username_input.text().strip()
        if not owner_username:
            QMessageBox.warning(self, "Error", "Please enter an owner's username.")
            return

        self.loading_label.setVisible(True)
        try:
            filter_results = self.client.filter_by_owner(owner_username)

            if filter_results.startswith('{') or filter_results.startswith('['): 
                products = json.loads(filter_results)
            else:
                QMessageBox.critical(self, "Error", "The server did not return valid JSON.")
                return

            if not isinstance(products, list):
                raise ValueError("Expected a list of products, but got a different structure.")

            if not products:
                QMessageBox.information(self, "No Results", "No products found for the specified owner.")
                return

            self.display_filter_results(products)
        except json.JSONDecodeError:
            QMessageBox.critical(self, "Error", "Failed to parse server response as JSON.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Filtering failed: {str(e)}")
        finally:
            self.loading_label.setVisible(False)

    def display_filter_results(self, products):
        """Display the filtered results in the table, including product images."""
        self.filter_result_table.setRowCount(len(products))

        for row, product in enumerate(products):
            try:
                self.filter_result_table.setItem(row, 0, QTableWidgetItem(str(product.get("id", "N/A"))))
                self.filter_result_table.setItem(row, 1, QTableWidgetItem(product.get("name", "N/A")))
                self.filter_result_table.setItem(row, 2, QTableWidgetItem(f"${product.get('price', 0)}"))
                self.filter_result_table.setItem(row, 3, QTableWidgetItem(product.get("description", "No description")))
                self.filter_result_table.setItem(row, 4, QTableWidgetItem(product.get("owner", "N/A")))
                available_quantity = product.get("available_quantity", 0)
                self.filter_result_table.setItem(row, 5, QTableWidgetItem(str(available_quantity)))
                average_rating = product.get("average_rating", 0)
                self.filter_result_table.setItem(row, 6, QTableWidgetItem(f"{average_rating}/5 stars"))

                # Add "Add to Cart" button
                add_to_cart_button = QPushButton("Add to Cart")
                add_to_cart_button.setEnabled(available_quantity > 0)  # Disable if quantity is 0
                add_to_cart_button.clicked.connect(lambda _, p=product: self.add_to_cart(p))
                self.filter_result_table.setCellWidget(row, 7, add_to_cart_button)


                rate_button = QPushButton("Rate")
                rate_button.clicked.connect(lambda _, p=product: self.rate_product(p))
                self.filter_result_table.setCellWidget(row, 6, rate_button)

                image_path = product.get("image_path", None)
                if image_path and os.path.exists(image_path):
                    pixmap = QPixmap(image_path)
                    pixmap = pixmap.scaled(100, 100, Qt.KeepAspectRatio)
                    image_label = QLabel()
                    image_label.setPixmap(pixmap)
                    self.filter_result_table.setCellWidget(row, 4, image_label)
                else:
                    self.filter_result_table.setItem(row, 4, QTableWidgetItem("No Image"))
            except Exception as e:
                for col in range(8):
                    self.filter_result_table.setItem(row, col, QTableWidgetItem("Error"))
                print(f"Error displaying product: {e}")
    def rate_product(self, product):
        """Rate a product and refresh filtered results."""
        rating, ok = QInputDialog.getInt(self, "Rate Product", "Enter your rating (1-5):", min=1, max=5)
        if ok:
            try:
                result = self.client.rate_product(product["id"], rating)
                if result:
                    QMessageBox.information(self, "Success", "Rating submitted successfully!")
                    self.filter_by_owner()  # Refresh filtered results
                else:
                    QMessageBox.warning(self, "Error", "Failed to submit rating.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"An error occurred: {str(e)}")

                
    def add_to_cart(self, product):
        """Add a product to the cart and refresh the filtered results."""
        self.cart.append(product)
        QMessageBox.information(self, "Cart", f"Added {product['name']} to the cart.")
        self.filter_by_owner()  # Refresh filtered results

    def checkout(self):
        """Navigate to the checkout page if the cart is not empty."""
        if not self.cart:
            QMessageBox.warning(self, "Cart is Empty", "Your cart is empty. Please add items to the cart before checking out.")
            return
        self.checkout_page = CheckoutPage(self.client, self.cart)
        self.checkout_page.show()
        self.close()
class CheckoutPage(QWidget):
    def __init__(self, client, cart):
        super().__init__()
        self.setWindowTitle("Checkout")
        self.client = client
        self.cart = cart  # Shared cart list
        self.resize(800, 600)

        self.main_layout = QVBoxLayout()

        # Table for cart items
        self.cart_table = QTableWidget()
        self.cart_table.setColumnCount(5)
        self.cart_table.setHorizontalHeaderLabels(
            ["ID", "Name", "Price", "Quantity", "Remove"]
        )
        self.cart_table.horizontalHeader().setStretchLastSection(True)
        self.main_layout.addWidget(self.cart_table)

        # Total price label
        self.total_price_label = QLabel("Total Price: $0")
        self.main_layout.addWidget(self.total_price_label)

        # Buttons
        self.button_layout = QHBoxLayout()
        self.back_button = QPushButton("Back")
        self.back_button.clicked.connect(self.go_back)
        self.confirm_button = QPushButton("Confirm Purchase")
        self.confirm_button.clicked.connect(self.confirm_purchase)
        self.button_layout.addWidget(self.back_button)
        self.button_layout.addWidget(self.confirm_button)

        self.main_layout.addLayout(self.button_layout)
        self.setLayout(self.main_layout)

        self.display_cart()

    def display_cart(self):
        """Display items in the cart and calculate the total price."""
        self.cart_table.setRowCount(len(self.cart))
        total_price = 0

        for row, product in enumerate(self.cart):
            total_price += product.get("price", 0)

            self.cart_table.setItem(row, 0, QTableWidgetItem(str(product.get("id", "N/A"))))
            self.cart_table.setItem(row, 1, QTableWidgetItem(product.get("name", "N/A")))
            self.cart_table.setItem(row, 2, QTableWidgetItem(f"${product.get('price', 0)}"))
            self.cart_table.setItem(row, 3, QTableWidgetItem("1"))  # Assuming 1 item per add

            # Add "Remove" button
            remove_button = QPushButton("Remove")
            remove_button.clicked.connect(lambda _, r=row: self.remove_from_cart(r))
            self.cart_table.setCellWidget(row, 4, remove_button)

        self.total_price_label.setText(f"Total Price: ${total_price}")

    def remove_from_cart(self, row):
        """Remove an item from the cart."""
        del self.cart[row]
        self.display_cart()

    def confirm_purchase(self):
        """Confirm purchase and update quantities dynamically."""
        if not self.cart:
            QMessageBox.warning(self, "Cart Empty", "There are no items in the cart to purchase.")
            return

        try:
            for product in self.cart:
                self.client.update_quantity(product["id"], -1)  # Update quantity on the server
            QMessageBox.information(self, "Success", "Purchase confirmed!")
            self.cart.clear()
            self.display_cart()

            # Refresh caller page
            if hasattr(self.previous_page, "load_products"):
                self.previous_page.load_products()
            elif hasattr(self.previous_page, "search"):
                self.previous_page.search()
            elif hasattr(self.previous_page, "filter_by_budget"):
                self.previous_page.filter_by_budget()
            elif hasattr(self.previous_page, "filter_by_owner"):
                self.previous_page.filter_by_owner()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"An error occurred: {str(e)}")

    def go_back(self):
        """Go back to the previous page."""
        self.previous_page = View_Products(self.client)  # Replace with the appropriate caller page
        self.previous_page.cart = self.cart  # Ensure the cart is preserved
        self.previous_page.show()
        self.close()

class PostItemPage(QWidget):
    def __init__(self, client):
        super().__init__()
        self.setWindowTitle("Post Item for Sale")
        self.resize(400, 400)
        self.client = client

        layout = QVBoxLayout()

        # Item Name
        self.name_label = QLabel("Item Name:")
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter the item name")

        # Description
        self.description_label = QLabel("Description:")
        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("Enter a brief description")

        # Price
        self.price_label = QLabel("Price:")
        self.price_input = QLineEdit()
        self.price_input.setPlaceholderText("Enter the price (e.g., 19.99)")

        # Amount
        self.amount_label = QLabel("Quantity:")
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Enter the quantity available")

        # Image
        self.image_label = QLabel("Optional Image:")
        self.image_path_display = QLineEdit()
        self.image_path_display.setReadOnly(True)
        self.browse_button = QPushButton("Browse")
        self.browse_button.clicked.connect(self.browse_image)

        # Submit and Back Buttons
        self.submit_button = QPushButton("Post Item")
        self.submit_button.clicked.connect(self.post_item)
        self.back_button = QPushButton("Back to Main")
        self.back_button.clicked.connect(self.back_to_main)

        # Layout setup
        layout.addWidget(self.name_label)
        layout.addWidget(self.name_input)
        layout.addWidget(self.description_label)
        layout.addWidget(self.description_input)
        layout.addWidget(self.price_label)
        layout.addWidget(self.price_input)
        layout.addWidget(self.amount_label)
        layout.addWidget(self.amount_input)
        layout.addWidget(self.image_label)
        layout.addWidget(self.image_path_display)
        layout.addWidget(self.browse_button)
        layout.addWidget(self.submit_button)
        layout.addWidget(self.back_button)

        self.setLayout(layout)

    def browse_image(self):
        """Open a file dialog to browse and select an image."""
        file_dialog = QFileDialog()
        file_path, _ = file_dialog.getOpenFileName(self, "Select Image", "", "Image Files (*.png *.jpg *.jpeg *.bmp)")
        if file_path:
            self.image_path_display.setText(file_path)

    def post_item(self):
        """Send item details to the server for posting."""
        name = self.name_input.text().strip()
        description = self.description_input.toPlainText().strip()
        price = self.price_input.text().strip()
        amount = self.amount_input.text().strip()
        image_path = self.image_path_display.text().strip()

        if not name or not description or not price or not amount:
            QMessageBox.warning(self, "Error", "Please fill in all mandatory fields.")
            return

        if not price.replace('.', '', 1).isdigit() or not amount.isdigit():
            QMessageBox.warning(self, "Error", "Price and Quantity must be numeric values.")
            return

        try:
            result = self.client.sell_item(name, float(price), description, image_path, int(amount))

            if result:
                QMessageBox.information(self, "Success", "Item posted successfully!")
                self.clear_inputs()
            else:
                QMessageBox.warning(self, "Error", "Failed to post item. Please try again.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"An error occurred: {str(e)}")

    def clear_inputs(self):
        """Clear all input fields."""
        self.name_input.clear()
        self.description_input.clear()
        self.price_input.clear()
        self.amount_input.clear()
        self.image_path_display.clear()

    def back_to_main(self):
        """Navigate back to the main page."""
        self.main_page = MainPage(self.client)
        self.main_page.show()
        self.close()

app = QApplication(sys.argv)
homepage = HomePage()
homepage.show()
sys.exit(app.exec_())