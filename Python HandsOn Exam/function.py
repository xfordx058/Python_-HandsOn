ProductList = []

def Menu():
    while True:
        print("\nMenu:\n"
              "1. Add new product\n"
              "2. Update Product Quantity\n"
              "3. Display Product List\n"
              "4. Calculate Total Inventory Value\n"
              "5. Generate Inventory Report\n"
              "6. Exit\n")
        
        choice = input("Enter your choice: ")
        
        if choice not in ['1', '2', '3', '4', '5', '6']:
            print("Invalid choice, please choose only (1-6).")
        
        elif choice == '1':
            AddProduct()
            
        elif choice == '2':
            UpdateQuantity()
            
        elif choice == '3':
            ShowAllProducts()
        
        elif choice == '4':
            calculateTotalInventoryValue()
        
        elif choice == '5':
            generateInventoryReport()
        
        elif choice == '6':
            print("Thank you for using the Inventory Management System. Goodbye!")
            break


def AddProduct():
    try:
        productID = input("Enter Product ID: ").strip().capitalize()
        productName = input("Enter Product Name: ").strip().capitalize()
        productPrice = float(input("Enter Price: "))
        
        if productPrice <= 0:
            print("Price must be greater than zero.")
            return
        
        productQuantity = int(input("Enter Quantity: "))
        if productQuantity <= 0:
            print("Quantity must be greater than zero.")
            return
        
        for product in ProductList:
            if product["ID"] == productID or product["Name"] == productName:
                print("Product already exists, please try again!")
                return
                       
        ProductList.append({
            "ID": productID, 
            "Name": productName, 
            "Price": productPrice, 
            "Quantity": productQuantity
        })
        print("✔ Product Added Successfully!") 
 
    except ValueError:
        print("Please enter a valid value!")


def UpdateQuantity():
    if not ProductList:
        print("No products available to update!")
        return
        
    productID = input("Enter the Product ID to update quantity: ")
    
    for product in ProductList:
        if product["ID"].lower() == productID.lower():
            try:
                new_quantity = int(input(f"Enter new quantity for {product['Name']}: "))
                if new_quantity <= 0:
                    print("Quantity must be greater than zero.")
                    return
                
                product["Quantity"] = new_quantity
                print("\n✔ Quantity Successfully Updated!")
                return
            
            except ValueError:
                print("Please enter a valid number for quantity!")
                return
    
    print("Product Not Found!")


def ShowAllProducts():
    if not ProductList:
        print("No products available to display!")
        return
    
    print("\nProduct ID | Name                 | Price      | Quantity")
    print("-----------|----------------------|------------|---------")
    
    for product in ProductList:
        print(f" {product['ID']:<10}| {product['Name']:<20} | ₱{product['Price']:<10.2f}| {product['Quantity']:<8}")


def calculateTotalInventoryValue():
    if not ProductList:
        print("No products available to calculate the total value!")
        return
    
    total = [t["Price"] * t["Quantity"] for t in ProductList]
    print(f"Total Inventory Value is ₱{sum(total):.2f}.")


def generateInventoryReport():
    if not ProductList:
        print("No products available to generate report!")
        return
    
    lowStock = [p for p in ProductList if p["Quantity"] < 10]
    highestStock = max(ProductList, key=lambda x: x["Quantity"])
    averagePrice = sum(p["Price"] for p in ProductList) / len(ProductList)
    
    print("\nInventory Report:")
    
    print("\nProducts with Low Stock (Quantity < 10):")
    if lowStock:
        for product in lowStock:
            print(f"- {product['Name']} (ID: {product['ID']}, Quantity: {product['Quantity']})")
    else:
        print("None")
    
    print(f"\nProduct with Highest Stock:\n- {highestStock['Name']} ({highestStock['Quantity']} units)")
    print(f"\nAverage Price of All Products: ₱{averagePrice:.2f}")
